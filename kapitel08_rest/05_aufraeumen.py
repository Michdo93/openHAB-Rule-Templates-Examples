"""Löscht die Regel aus diesem Kapitel wieder."""
from openhab import Rules
from verbindung import verbinden

print(Rules(verbinden()).deleteRule("rest-zaehler"))
