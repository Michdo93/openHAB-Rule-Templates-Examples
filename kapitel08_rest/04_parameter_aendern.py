"""Ändert einen Parameter und erzeugt die Regel neu aus dem Template."""
from openhab import Rules
from verbindung import verbinden

client = verbinden()
rules = Rules(client)

print("vorher:", rules.getConfiguration("rest-zaehler"))
print(rules.updateConfiguration("rest-zaehler",
      {"meter": "RT_Impulse_Roh", "total": "RT_Impulse_Gesamt"}))
print("nach dem Ändern:", rules.getTriggers("rest-zaehler")[0]["configuration"])

# Die Bibliothek kennt /regenerate noch nicht, darum der direkte Aufruf
print(client.post("/rules/rest-zaehler/regenerate"))
print("nach dem Regenerieren:", rules.getTriggers("rest-zaehler")[0]["configuration"])
