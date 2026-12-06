// Parity: app/robot.js vs esperimenti/E08_tre_opzioni.json (different random draws, so statistical tolerance).
const M = require("./motore.js"), Rb = require("./robot.js"), E = require("../esperimenti/E08_tre_opzioni.json");
const R = Rb.make(E.robot, M, 10000); let bad = 0, n = 0;
const chk = (lab, a, b, tol) => { n++; const ok = Math.abs(a - b) <= tol; if (!ok) bad++; console.log((ok ? "ok  " : "FAIL"), lab, Math.round(a * 1000) / 1000, Math.round(b * 1000) / 1000) };
for (const [nome, floor] of [["Tranquilla", 300000], ["Equilibrata", 250000]]) {
  const o = R.calc({ floor, mix: { AZ: 50, INNOV: 25, ORO: 25, LIQ: 0 }, Y: E.robot.btp_oggi, infl: 1.035, goal: 400000 });
  chk(nome + " btp_euro", o.btp_euro, E.scenari.base[nome].composizione.btp_euro, 1);
  for (const sc of ["base", "prudente", "pessimista"]) {
    const e = E.scenari[sc][nome], r = o.scen[sc];
    for (const p of [5, 50, 95]) chk(`${nome} ${sc} p${p}`, r.finale[p] / e.finale[p], 1, .015);
    chk(`${nome} ${sc} P400`, r.p_obiettivo, e.p400, .025); chk(`${nome} ${sc} Ppotere`, r.p_perdita_potere, e.p_perdita_potere, .025);
    chk(`${nome} ${sc} calo95`, r.calo_brutto, e.calo.caso_brutto, .01); chk(`${nome} ${sc} P>15`, r.p_oltre_15, e.calo.p_oltre_15, .025);
  }
}
console.log(`${n - bad}/${n} ok`); process.exit(bad ? 1 : 0);
