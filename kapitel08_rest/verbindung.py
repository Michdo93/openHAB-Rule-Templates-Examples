"""Gemeinsame Verbindung für alle Beispiele dieses Kapitels.

Adresse und Token kommen aus den Umgebungsvariablen OPENHAB_URL und
OPENHAB_TOKEN (siehe .env.example im Hauptordner).
"""
import os
from openhab import OpenHABClient

def verbinden():
    url = os.environ.get("OPENHAB_URL", "http://localhost:8080")
    token = os.environ["OPENHAB_TOKEN"]
    return OpenHABClient(url=url, token=token)
