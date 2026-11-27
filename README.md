# openHAB Rule Templates – Beispiele zum Buch

Begleit-Repository zum Buch **»openHAB Rule Templates – Regelvorlagen verstehen,
einsetzen, schreiben und veröffentlichen«** von Michael Christian Dörflinger.

Das Repository enthält die eigenen Templates aus Teil IV, die Laborkonfiguration,
mit der alle Templates aus Teil III geprüft wurden, korrigierte Fassungen
fehlerhafter Templates, die REST-Beispiele aus Kapitel 8 und eine kleine
Testhilfe für Templates. Alle Dateien wurden mit **openHAB 5.2.3** getestet.

## Die eigenen Templates

| Datei | UID | Zweck | Sprache | Version |
|---|---|---|---|---|
| `templates/rt-fenster-heizung.yaml` | `rt-fenster-heizung` | Fenster offen → Heizung absenken, alten Wert wiederherstellen | JavaScript | 1.1 |
| `templates/rt-akku-waechter.yaml` | `rt-akku-waechter` | Ladestände einer Gruppe überwachen, schwache Geräte melden | Python | 1.0 |
| `templates/rt-licht-nachlauf.yaml` | `rt-licht-nachlauf` | Licht bei Bewegung mit verlängerbarem Nachlauf | Rules DSL | 1.0 |
| `templates/rt-parameter-spielwiese.yaml` | `rt-parameter-spielwiese` | zeigt alle Parametertypen und Kontexte | JavaScript | – |

Voraussetzungen: openHAB 5.2 oder neuer; je nach Template das Add-on
**JavaScript Scripting** oder **Python Scripting**.

### Installation als Datei

```bash
sudo mkdir -p /etc/openhab/yaml/rt-templates
sudo cp templates/*.yaml /etc/openhab/yaml/rt-templates/
```

Die Templates erscheinen sofort in der MainUI unter *Einstellungen → Regeln → +*.
Regeln lassen sich dort über das Formular oder als Rule Stub anlegen
(Beispiel: `regeln/rt-eigene-instanzen.yaml`).

Nur die Templates holen, ohne den Rest des Repositorys (Kapitel 37):

```bash
cd /etc/openhab/yaml
git clone --no-checkout --depth 1 \
    https://github.com/Michdo93/openHAB-Rule-Templates-Examples.git sammlung
cd sammlung
git sparse-checkout set --no-cone /templates/
git checkout main
```

## Inhalt

| Ordner | Kapitel | Inhalt |
|---|---|---|
| `openhab-conf/` | 11 | Labor-Items und -Things, Rule Stubs für die Templates aus Teil III, Hilfsregeln |
| `kapitel08_rest/` | 8 | Templates und Template-Regeln über die REST-API (Python) |
| `korrekturen/` | 12, 17, 20 | korrigierte Fassungen von Debounce, Threshold Alert, Meter Reading (EPL-2.0) |
| `kapitel27_von_der_regel/` | 27 | Ausgangsregel, aus der das Fenster-Template entstanden ist |
| `templates/` | 27–33 | die eigenen Templates |
| `regeln/` | 27, 33 | Rule Stubs für die eigenen Templates |
| `kapitel29_platzhalter/` | 29 | Versuche zu Platzhaltern, absichtlich fehlerhafte Beispiele |
| `kapitel30_sprachen/` | 30 | ein Template mit Aktionen in JavaScript, Python und Rules DSL |
| `tests/` | 32, 35 | Testhilfe `templatetest.py`, Tests, statische Prüfung `pruefe_dateien.py` |
| `kapitel36_pflege/` | 36 | Ausgangsfassung für den Versuch zu neuen Template-Versionen |
| `kapitel37_sammlung/` | 37 | Liste für den Add-on-Dienst *JSON Drittanbieter Add-Ons* |
| `.github/workflows/` | 35 | statische Prüfung bei jedem Push |

## Laborkonfiguration

```bash
sudo cp openhab-conf/items/*.items   /etc/openhab/items/
sudo cp openhab-conf/things/*.things /etc/openhab/things/
sudo cp openhab-conf/yaml/*.yaml     /etc/openhab/yaml/
```

Die Rule Stubs in `openhab-conf/yaml/rt-instanzen.yaml` setzen die Templates aus
[openhab-rules-tools](https://github.com/rkoshak/openhab-rules-tools) und
[openhab-rule-templates](https://github.com/mherwege/openhab-rule-templates)
voraus. Das MQTT-Thing erwartet einen Broker auf `localhost:1883`.

## Tests und REST-Beispiele

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env          # API-Token eintragen
set -a; . ./.env; set +a
python tests/test_eigene_templates.py
python tests/pruefe_dateien.py templates/*.yaml
python kapitel08_rest/01_templates_auflisten.py
```

Die Tests legen Regeln an, setzen Zustände der Labor-Items und löschen die
Regeln danach wieder. Sie gehören auf ein Testsystem, nicht auf das eigene Haus.

## Lizenz

MIT, siehe `LICENSE`. Ausgenommen sind die Dateien in `korrekturen/`: Sie beruhen
auf Templates von Rich Koshak und stehen wie diese unter der EPL-2.0.

## Unterstützung

Wenn dir das Buch oder die Beispiele geholfen haben, freue ich mich über einen Kaffee:

[![Buy Me A Coffee](https://img.shields.io/badge/Buy%20Me%20a%20Coffee-ffdd00?style=flat&logo=buy-me-a-coffee&logoColor=black)](https://buymeacoffee.com/Michdo93)
