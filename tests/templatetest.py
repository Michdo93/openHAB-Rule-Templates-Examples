"""Kleine Testhilfe für Rule Templates über die REST-API.

Legt für jeden Test eine Regel aus einem Template an, setzt Zustände,
wartet und prüft das Ergebnis. Danach wird die Regel wieder gelöscht.
Adresse und Token kommen aus OPENHAB_URL und OPENHAB_TOKEN.
"""
import os, time
from openhab import OpenHABClient, Items, Rules

client = OpenHABClient(url=os.environ.get("OPENHAB_URL", "http://localhost:8080"),
                       token=os.environ["OPENHAB_TOKEN"])
items, rules = Items(client), Rules(client)
fehler = 0

def zustand(item):
    return items.getItemState(item)

def setzen(item, wert):
    items.updateItemState(item, str(wert))

def befehl(item, wert):
    items.sendCommand(item, str(wert))

def pruefen(text, ist, soll):
    global fehler
    ok = str(ist) == str(soll)
    fehler += 0 if ok else 1
    marke = "OK    " if ok else "FEHLER"
    zusatz = "" if ok else f" (erwartet {soll!r})"
    print(f"  {marke} {text}: {ist!r}{zusatz}")

class Regel:
    """Regel aus einem Template für die Dauer eines Tests."""
    def __init__(self, uid, template, konfiguration):
        self.uid = uid
        rules.deleteRule(uid)
        antwort = rules.createRule({"uid": uid, "name": f"Test {uid}",
                                    "templateUID": template,
                                    "configuration": konfiguration})
        if "error" in antwort:
            raise RuntimeError(antwort["error"])
        time.sleep(1)
    def neu_erzeugen(self):
        """Regel aus dem Template neu erzeugen (Regenerate)."""
        client.post(f"/rules/{self.uid}/regenerate")
        time.sleep(1)
    def __enter__(self):
        r = rules.getRule(self.uid)
        pruefen("templateState", r.get("templateState"), "instantiated")
        return self
    def __exit__(self, *args):
        rules.deleteRule(self.uid)

class Pause:
    """Hält andere Regeln an, die dieselben Items verwenden."""
    def __init__(self, *uids):
        self.uids = uids
    def __enter__(self):
        for uid in self.uids:
            rules.disable(uid)
        return self
    def __exit__(self, *args):
        for uid in self.uids:
            rules.enable(uid)

def ergebnis():
    print(f"\n{fehler} Fehler")
    raise SystemExit(1 if fehler else 0)
