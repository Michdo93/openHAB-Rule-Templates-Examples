"""Listet alle Rule Templates mit ihren Parametern auf."""
from openhab import Templates
from verbindung import verbinden

client = verbinden()
templates = Templates(client).getTemplates(language="de")

for t in sorted(templates, key=lambda t: t["uid"]):
    namen = [p["name"] for p in t.get("configDescriptions", [])]
    print(f'{t["uid"]:28} {t["label"]}')
    print(f'{"":28} Parameter: {", ".join(namen) or "keine"}')
