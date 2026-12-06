"""Inline engine + data into app/portafoglio.html. Run after esporta_app.py."""
from pathlib import Path
APP = Path(__file__).resolve().parents[1] / "app"
t = (APP / "portafoglio.template.html").read_text(encoding="utf-8")
t = t.replace("/*__MOTORE__*/", (APP / "motore.js").read_text(encoding="utf-8")).replace("/*__DATA__*/null", (APP / "dati_app.json").read_text(encoding="utf-8"))
(APP / "portafoglio.html").write_text(t, encoding="utf-8")
print("ok", len(t) // 1024, "KB")
