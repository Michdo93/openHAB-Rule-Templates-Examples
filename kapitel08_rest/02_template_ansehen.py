"""Zeigt ein Template im Detail: Parameter und Module."""
import sys
from openhab import Templates
from verbindung import verbinden

uid = sys.argv[1] if len(sys.argv) > 1 else "ohrt-meterReading"
t = Templates(verbinden()).getTemplate(uid)

print(f'{t["uid"]}: {t["label"]}')
print(f'Beschreibung: {t.get("description", "")}')
for p in t.get("configDescriptions", []):
    pflicht = "Pflicht" if p.get("required") else "optional"
    print(f'  {p["name"]:10} {p["type"]:8} {pflicht:8} {p.get("context", "")}')
for art in ("triggers", "conditions", "actions"):
    for m in t.get(art, []):
        cfg = {k: v for k, v in m["configuration"].items() if k != "script"}
        print(f'  {art[:-1]:9} {m["id"]:22} {m["type"]} {cfg}')
