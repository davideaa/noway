"""Build app/confronto.html from the template and E10 (+ compositions from E08)."""
import json
from pathlib import Path
R = Path(__file__).resolve().parents[1]
d = json.loads((R / "esperimenti/E10_confronto.json").read_text(encoding="utf-8"))
e8 = json.loads((R / "esperimenti/E08_tre_opzioni.json").read_text(encoding="utf-8"))
d["pavimenti"] = {"Tranquilla": 300000, "Equilibrata": 250000, "Crescita": None, "S&P 500": None}
d["e11"] = json.loads((R / "esperimenti/E11_ribilanciamento.json").read_text(encoding="utf-8"))
d["btp_oggi"] = e8["robot"]["btp_oggi"]
d["composizione"] = {k: e8["scenari"]["base"][k]["composizione"] for k in ("Tranquilla", "Equilibrata")}
blob = json.dumps(d, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
t = (R / "app/confronto.template.html").read_text(encoding="utf-8").replace("/*__DATA__*/null", blob)
(R / "app/confronto.html").write_text(t, encoding="utf-8"); print("ok", len(t) // 1024, "KB")
