"""Legt eine Regel aus einem Template an (verwaltete Regel)."""
from openhab import Rules
from verbindung import verbinden

regel = {
    "uid": "rest-zaehler",
    "name": "Zählerstand (per REST angelegt)",
    "templateUID": "ohrt-meterReading",
    "configuration": {"meter": "RT_Zaehler_Roh", "total": "RT_Zaehler_Gesamt"},
}

rules = Rules(verbinden())
print(rules.createRule(regel))

r = rules.getRule("rest-zaehler")
print("templateState:", r.get("templateState"))
print("Trigger:", [t["configuration"] for t in r["triggers"]])
