// Portfolio engine for the interactive page. Mirrors codice/simula.py run() (rule=None) exactly.
// Works in the browser (window.Motore) and in node (module.exports) for the parity test.
(function (root) {
  const ASSETS = ["AZ", "BUND", "BTP", "LIQ", "ORO", "INNOV", "ILB"];
  const TER = { AZ: .0020, BUND: .0015, BTP: .0015, LIQ: .0010, ORO: .0015, INNOV: .0035, ILB: .0012 };
  const TAX = { AZ: .26, BUND: .125, BTP: .125, LIQ: .125, ORO: .26, INNOV: .26, ILB: .125 };
  const TRADE = .0010, BOLLO = .0020;

  // D: {date:[YYYY-MM], AZ:[...], ...}; w: weights summing to 1; i0,i1: month index range [i0,i1)
  function simula(D, w, i0, i1, opt) {
    opt = opt || {};
    const reb = opt.ribilancia !== false, costs = opt.costi !== false, taxes = opt.tasse !== false;
    const k = ASSETS.length, tg = ASSETS.map(a => w[a] || 0);
    let h = tg.slice(), basis = tg.slice();
    const V = [], NET = [], RET = [], TAXP = [];
    for (let t = i0; t < i1; t++) {
      let v0 = 0; for (let j = 0; j < k; j++) v0 += h[j];
      const month = +D.date[t].slice(5, 7);
      if (t > i0 && reb && month === 1) {
        let taxpaid = 0, absd = 0;
        for (let j = 0; j < k; j++) {
          const d = tg[j] * v0 - h[j];
          const sell = d < 0 ? -d : 0;
          const frac = h[j] > 0 ? sell / h[j] : 0;
          const gain = sell - basis[j] * frac;
          if (taxes && gain > 0) taxpaid += TAX[ASSETS[j]] * gain;
          basis[j] = basis[j] * (1 - frac) + (d > 0 ? d : 0);
          h[j] = h[j] + d; absd += Math.abs(d);
        }
        const tc = (costs ? TRADE * absd : 0) + taxpaid, sc = (v0 - tc) / v0;
        for (let j = 0; j < k; j++) { h[j] *= sc; basis[j] *= sc; }
        TAXP.push(taxpaid);
      } else TAXP.push(0);
      let v1 = 0, latent = 0;
      for (let j = 0; j < k; j++) {
        const a = ASSETS[j], r = tg[j] > 0 || h[j] > 0 ? (D[a][t] || 0) : 0;
        h[j] = h[j] * (1 + r) * (1 - (costs ? TER[a] / 12 : 0));
        if (costs) h[j] *= (1 - BOLLO / 12);
        v1 += h[j];
        if (taxes && h[j] > basis[j]) latent += TAX[a] * (h[j] - basis[j]);
      }
      V.push(v1); NET.push(v1 - latent); RET.push(v1 / (t === i0 ? 1 : v0) - 1);
    }
    return { V, NET, RET, TAXP };
  }

  function maxDD(v) {
    let peak = 1, m = 0, at = -1, pk = -1, pkAt = -1;
    for (let i = 0; i < v.length; i++) {
      if (v[i] > peak) { peak = v[i]; pk = i; }
      const d = 1 - v[i] / peak; if (d > m) { m = d; at = i; pkAt = pk; }
    }
    return { dd: m, at, peakAt: pkAt };
  }
  const mean = a => a.reduce((s, x) => s + x, 0) / a.length;
  const sd = a => { const m = mean(a); return Math.sqrt(a.reduce((s, x) => s + (x - m) ** 2, 0) / (a.length - 1)); };
  function Phi(x) { // normal CDF (Abramowitz-Stegun 7.1.26 via erf)
    const s = x < 0 ? -1 : 1, z = Math.abs(x) / Math.SQRT2, t = 1 / (1 + .3275911 * z);
    const y = 1 - (((((1.061405429 * t - 1.453152027) * t) + 1.421413741) * t - .284496736) * t + .254829592) * t * Math.exp(-z * z);
    return .5 * (1 + s * y);
  }

  // metrics. rf: LIQ monthly returns over same range; infl: monthly inflation; dsr: {sr0, n}
  function metriche(sim, rf, infl, dsr) {
    const r = sim.RET, n = r.length, ex = r.map((x, i) => x - rf[i]);
    const net = sim.NET[n - 1], cagr = Math.pow(net, 12 / n) - 1;
    const dd = maxDD(sim.V);
    let ci = 1; for (const x of infl) ci *= 1 + x;
    const real = Math.pow(net / ci, 12 / n) - 1;
    const sr = mean(ex) / sd(ex), down = Math.sqrt(mean(ex.map(x => Math.min(0, x) ** 2)));
    const m = mean(ex), s = sd(ex);
    const skew = mean(ex.map(x => ((x - m) / s) ** 3)), kurt = mean(ex.map(x => ((x - m) / s) ** 4));
    let dsrv = null;
    if (dsr) dsrv = Phi((sr - dsr.sr0) * Math.sqrt(n - 1) / Math.sqrt(1 - skew * sr + (kurt - 1) / 4 * sr * sr));
    // recovery: longest stretch below previous peak
    let peak = 1, cur = 0, lng = 0;
    for (const v of sim.V) { if (v >= peak) { peak = v; cur = 0; } else { cur++; if (cur > lng) lng = cur; } }
    return { cagr, real, vol: sd(r) * Math.sqrt(12), dd: dd.dd, ddAt: dd.at, ddPeakAt: dd.peakAt, sharpe: sr * Math.sqrt(12),
      sortino: m / down * Math.sqrt(12), calmar: dd.dd > 0 ? cagr / dd.dd : null, dsr: dsrv, recupero: lng, net, mesi: n };
  }

  function rng(seed) { let s = seed % 2147483647; if (s <= 0) s += 2147483646; return () => (s = s * 16807 % 2147483647) / 2147483647; }

  // block bootstrap joint months; returns percentiles of final net value (nominal & real) and DD probabilities
  function montecarlo(r, infl, taxRate, years, paths, seed) {
    const n = r.length, H = years * 12, B = 12, rand = rng(seed || 7);
    const finN = new Float64Array(paths), finR = new Float64Array(paths), mdd = new Float64Array(paths);
    const fan = Array.from({ length: years + 1 }, () => new Float64Array(paths));
    for (let p = 0; p < paths; p++) {
      let v = 1, ci = 1, pk = 1, m = 0, step = 0;
      fan[0][p] = 1;
      while (step < H) {
        const s0 = Math.floor(rand() * n);
        for (let b = 0; b < B && step < H; b++, step++) {
          const i = (s0 + b) % n; v *= 1 + r[i]; ci *= 1 + infl[i];
          if (v > pk) pk = v; const d = 1 - v / pk; if (d > m) m = d;
          if ((step + 1) % 12 === 0) fan[(step + 1) / 12][p] = (v - taxRate * Math.max(0, v - 1)) / ci;
        }
      }
      finN[p] = v - taxRate * Math.max(0, v - 1); finR[p] = finN[p] / ci; mdd[p] = m;
    }
    const q = (arr, x) => { const a = Array.from(arr).sort((a, b) => a - b); return a[Math.min(a.length - 1, Math.floor(x * a.length))]; };
    const frac = (arr, f) => { let c = 0; for (const x of arr) if (f(x)) c++; return c / arr.length; };
    return { finN, finR, mdd, q, frac,
      fan: fan.map(a => [.05, .25, .5, .75, .95].map(x => q(a, x))) };
  }

  const api = { ASSETS, TER, TAX, simula, metriche, maxDD, montecarlo, Phi };
  if (typeof module !== "undefined" && module.exports) module.exports = api; else root.Motore = api;
})(typeof window !== "undefined" ? window : this);
