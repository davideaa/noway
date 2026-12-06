// In-page simulator for the "Prova tu" section. Mirrors codice/esperimento_08.py (floor options) with any weights.
// Needs Motore (app/motore.js). Browser: window.Robot; node: module.exports.
(function (root) {
  const TAX = { AZ: .26, INNOV: .26, ORO: .26, LIQ: .125 }, CAP = 250000, PCT = [5, 25, 50, 75, 95];
  const gmean = a => { let l = 0; for (const x of a) l += Math.log1p(x); return Math.expm1(l * 12 / a.length) };
  function shift(a, t) { let lo = -.05, hi = .05, k = 0; for (let i = 0; i < 60; i++) { k = (lo + hi) / 2; if (gmean(a.map(x => x + k)) < t) lo = k; else hi = k } return a.map(x => x + k) }
  function lcg(seed) { let s = seed; return () => (s = s * 16807 % 2147483647) / 2147483647 }
  function q(sorted, p) { const i = p / 100 * (sorted.length - 1), lo = Math.floor(i), hi = Math.ceil(i); return sorted[lo] + (sorted[hi] - sorted[lo]) * (i - lo) }
  function make(R, Motore, NP) {
    NP = NP || 5000; const n = R.date.length, rnd = lcg(8), IDX = new Int32Array(NP * 120);
    for (let p = 0; p < NP; p++) for (let b = 0; b < 10; b++) { const s = Math.floor(rnd() * n); for (let m = 0; m < 12; m++) IDX[p * 120 + b * 12 + m] = (s + m) % n }
    const scen = {}; for (const k in R.scenari) { const D = { date: R.date }; for (const a of ["AZ", "INNOV", "ORO", "LIQ"]) D[a] = R.scenari[k][a] != null ? shift(R[a], R.scenari[k][a]) : R[a].slice(); scen[k] = D }
    let ppY = null, PP = null;
    function prices(Y) {                       // BTP bought at par today with coupon = Y, repriced on bootstrapped yield changes
      if (ppY === Y) return PP; ppY = Y; PP = new Float32Array(NP * 120);
      const G = 341, gl = -.02, gs = .17 / (G - 1), tab = new Float64Array(120 * G);
      for (let j = 0; j < 120; j++) { const m = 119 - j; for (let g = 0; g < G; g++) { const y = gl + g * gs; if (m === 0) { tab[j * G + g] = 1; continue } let v = 0, last = 0; for (let mm = (m % 12 || 12); mm <= m; mm += 12) { v += Y / (1 + y) ** (mm / 12); last = mm } tab[j * G + g] = v + 1 / (1 + y) ** (last / 12) } }
      for (let p = 0; p < NP; p++) { let yl = Y; for (let j = 0; j < 120; j++) { yl += R.dy[IDX[p * 120 + j]]; const x = Math.min(Math.max((yl - gl) / gs, 0), G - 1), i = Math.min(Math.floor(x), G - 2), f = x - i; PP[p * 120 + j] = tab[j * G + i] * (1 - f) + tab[j * G + i + 1] * f } }
      return PP
    }
    // o: {floor, mix:{AZ,INNOV,ORO,LIQ} (any scale), Y, infl, goal}
    function calc(o) {
      const Y = o.Y, CPN = Y * .875, FF = 1 + 10 * CPN - 10 * .002, b = Math.min(1, (o.floor || 0) / FF / CAP), r = 1 - b;
      const tot = ["AZ", "INNOV", "ORO", "LIQ"].reduce((s, a) => s + (o.mix[a] || 0), 0) || 1, w = {}; let tw = 0;
      for (const a of ["AZ", "INNOV", "ORO", "LIQ"]) { w[a] = (o.mix[a] || 0) / tot; tw += w[a] * TAX[a] }
      const lm = (1 + R.liq * .875) ** (1 / 12), cash = new Float64Array(120); let c = 0;
      for (let t = 0; t < 120; t++) { c *= lm; if ((t + 1) % 12 === 0) c += CPN - .002; cash[t] = c }
      const P = b > 0 ? prices(Y) : null, need = CAP * o.infl ** 10, out = { btp: b, rischio: r, btp_euro: CAP * b, pavimento: b * CAP * (1 + 10 * CPN - 10 * .002), scen: {} };
      for (const k in scen) {
        const ret = r > 0 ? Motore.simula(scen[k], w, 0, n).RET : null, fin = new Float64Array(NP), dd = new Float64Array(NP), fan = Array.from({ length: 10 }, () => new Float64Array(NP));
        for (let p = 0; p < NP; p++) {
          let g = 1, peak = 1, m = 0;
          for (let t = 0; t < 120; t++) {
            if (ret) g *= 1 + ret[IDX[p * 120 + t]];
            const v = (b ? b * (P[p * 120 + t] + cash[t]) : 0) + r * g; if (v > peak) peak = v; else if (1 - v / peak > m) m = 1 - v / peak;
            if ((t + 1) % 12 === 0) { const net = CAP * ((b ? b * (P[p * 120 + t] + cash[t]) : 0) + r * (g - tw * Math.max(g - 1, 0))); fan[(t + 1) / 12 - 1][p] = net; if (t === 119) fin[p] = net }
          }
          dd[p] = m
        }
        const fs = Float64Array.from(fin).sort(), ds = Float64Array.from(dd).sort(); let pg = 0, pl = 0, p15 = 0;
        for (let p = 0; p < NP; p++) { if (fin[p] >= o.goal) pg++; if (fin[p] < need) pl++; if (dd[p] > .15) p15++ }
        out.scen[k] = { finale: Object.fromEntries(PCT.map(x => [x, q(fs, x)])), p_obiettivo: pg / NP, p_perdita_potere: pl / NP, calo_mediana: q(ds, 50), calo_brutto: q(ds, 95), p_oltre_15: p15 / NP,
          ventaglio: [[CAP, CAP, CAP, CAP, CAP]].concat(fan.map(a => { const s = a.sort(); return PCT.map(x => q(s, x)) })) }
      }
      return out
    }
    return { calc }
  }
  const api = { make, CAP };
  if (typeof module !== "undefined" && module.exports) module.exports = api; else root.Robot = api;
})(this);
