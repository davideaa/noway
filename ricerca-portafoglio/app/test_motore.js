// parity: JS engine vs Python simulator
const M = require("./motore.js"), F = require("./fixtures.json");
const D = F.D, n = D.date.length; let ok = 0, bad = 0;
for (const f of F.fix) {
  const w = f.pesi || F.preset[f.nome], s = M.simula(D, w, f.i0, n);
  const e = Math.max(Math.abs(s.V[s.V.length - 1] - f.V_fine), Math.abs(s.NET[s.NET.length - 1] - f.NET_fine), Math.abs(M.maxDD(s.V).dd - f.dd));
  if (e < 1e-9) ok++; else { bad++; console.log("DIFF", f.nome, f.i0, e, s.V[s.V.length - 1], f.V_fine); }
}
console.log("parità", ok, "/", ok + bad);
