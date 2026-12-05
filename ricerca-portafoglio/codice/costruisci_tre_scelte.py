"""Build app/tre_scelte.html: inline engine (motore.js), simulator (robot.js) and E08 data into the template."""
import json
from pathlib import Path
R = Path(__file__).resolve().parents[1]; APP = R / "app"
d = json.loads((R / "esperimenti/E08_tre_opzioni.json").read_text(encoding="utf-8"))
for sc in d["scenari"].values():
    for o in sc.values():
        for q in ("finale", "finale_oggi"): o[q] = {str(k): v for k, v in o[q].items()}
blob = json.dumps(d, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
t = (APP / "tre_scelte.template.html").read_text(encoding="utf-8")
t = t.replace("/*__MOTORE__*/", (APP / "motore.js").read_text(encoding="utf-8")).replace("/*__ROBOT__*/", (APP / "robot.js").read_text(encoding="utf-8")).replace("/*__DATA__*/null", blob).replace("/*__E09__*/null", (R / "esperimenti/E09_statistiche.json").read_text(encoding="utf-8").replace("</", "<\\/"))
(APP / "tre_scelte.html").write_text(t, encoding="utf-8"); print("ok", len(t) // 1024, "KB")
