"""Prüft Template-Dateien ohne openHAB (z. B. vor einem Commit).

Aufruf: python tests/pruefe_dateien.py templates/*.yaml
"""
import re, sys
import yaml

PLATZHALTER = re.compile(r"\{\{\s*([A-Za-z0-9_]+)\s*\}\}")
fehler = 0

def melden(datei, text):
    global fehler
    fehler += 1
    print(f"  FEHLER {datei}: {text}")

def pruefe(datei):
    roh = open(datei, encoding="utf-8").read()
    try:
        daten = yaml.safe_load(roh)
    except yaml.YAMLError as e:
        ort = getattr(e, "problem_mark", None)
        zeile = f", Zeile {ort.line + 1}" if ort else ""
        return melden(datei, f"kein gültiges YAML ({getattr(e, 'problem', e)}{zeile})")
    if not isinstance(daten, dict) or next(iter(daten), None) != "version":
        return melden(datei, "erster Schlüssel ist nicht 'version'")
    if re.search(r"^\s*script:\s*>", roh, re.M):
        melden(datei, "Skript als gefalteter Block (>), besser 'script: |'")
    for uid, t in (daten.get("ruleTemplates") or {}).items():
        if not t.get("label"):
            melden(datei, f"{uid}: label fehlt")
        if not (t.get("triggers") or t.get("conditions") or t.get("actions")):
            melden(datei, f"{uid}: kein Trigger, keine Bedingung, keine Aktion")
        parameter = set((t.get("configDescriptions") or {}).keys())
        genutzt = set(PLATZHALTER.findall(yaml.safe_dump(t, allow_unicode=True)))
        for name in sorted(genutzt - parameter):
            melden(datei, f"{uid}: Platzhalter {{{{{name}}}}} ohne Parameter")
        for name in sorted(parameter - genutzt):
            melden(datei, f"{uid}: Parameter {name} wird nicht verwendet")
        for name, p in (t.get("configDescriptions") or {}).items():
            if not p.get("label"):
                melden(datei, f"{uid}: Parameter {name} ohne label")
    print(f"geprüft: {datei}")

for datei in sys.argv[1:]:
    pruefe(datei)
print(f"\n{fehler} Fehler")
raise SystemExit(1 if fehler else 0)
