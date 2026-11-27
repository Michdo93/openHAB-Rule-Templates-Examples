# Korrigierte Fassungen

Die drei Dateien beruhen auf Templates aus
[rkoshak/openhab-rules-tools](https://github.com/rkoshak/openhab-rules-tools)
von Rich Koshak und stehen wie das Original unter der
[Eclipse Public License 2.0](https://www.eclipse.org/legal/epl-2.0/).
Sie sind **nicht** Teil der MIT-Lizenz dieses Repositorys.

| Datei | Original | Änderung | Kapitel |
|---|---|---|---|
| `rt-debounce-korrigiert.yaml` | `ohrt-debounce` | `recreate` beim Neuplanen des Timers | 12 |
| `rt-threshold-korrigiert.yaml` | `ohrt-threaholdAlert` | leerer Ruhezeitraum, `rateLimit` | 17 |
| `rt-meter-korrigiert.yaml` | `ohrt-meterReading` | `return` in der Bedingung, Tippfehler, `parseFloat` | 20 |

Vor dem Einsatz prüfen, ob Rich Koshak inzwischen selbst eine neue Version
veröffentlicht hat. Die Dateien gehören nach `conf/yaml` (Format openHAB 5.2).
