"""Prüft die drei eigenen Templates aus Teil IV."""
import time
from templatetest import Regel, Pause, setzen, befehl, zustand, pruefen, ergebnis

# Regeln aus regeln/rt-eigene-instanzen.yaml verwenden dieselben Items
with Pause("rt-wohnen-fenster", "rt-akkus", "rt-diele-licht"):
    print("rt-fenster-heizung")
    with Regel("test-fenster", "rt-fenster-heizung",
               {"fenster": "gRT_Fenster_Wohnen", "sollwert": "RT_Soll_Wohnen",
                "absenkung": 12, "verzoegerung": 2}) as regel:
        for f in ("RT_Fenster_Links", "RT_Fenster_Rechts"):
            setzen(f, "CLOSED")
        setzen("RT_Soll_Wohnen", "21 °C"); time.sleep(1)
        setzen("RT_Fenster_Links", "OPEN"); time.sleep(3.5)
        pruefen("abgesenkt", zustand("RT_Soll_Wohnen"), "12 °C")
        setzen("RT_Fenster_Links", "CLOSED"); time.sleep(1.5)
        pruefen("zurückgestellt", zustand("RT_Soll_Wohnen"), "21 °C")
        setzen("RT_Fenster_Rechts", "OPEN"); time.sleep(1)
        setzen("RT_Fenster_Rechts", "CLOSED")
        time.sleep(3)
        pruefen("kurz gelüftet, nicht abgesenkt", zustand("RT_Soll_Wohnen"), "21 °C")
        setzen("RT_Fenster_Links", "OPEN"); time.sleep(3.5)
        regel.neu_erzeugen()
        setzen("RT_Fenster_Links", "CLOSED"); time.sleep(1.5)
        pruefen("nach Regenerate zurückgestellt", zustand("RT_Soll_Wohnen"), "21 °C")

    print("rt-akku-waechter")
    with Regel("test-akku", "rt-akku-waechter",
               {"akkus": "gRT_Akkus", "schwelle": 30, "meldung": "RT_Akku_Meldung",
                "zeitplan": "0 0 18 * * ? *"}):
        for a, w in (("RT_Akku_Rauchmelder", 80), ("RT_Akku_Tuersensor", 70),
                     ("RT_Akku_Thermostat", 90)):
            setzen(a, w)
        time.sleep(2)
        pruefen("alle gut", zustand("RT_Akku_Meldung"), "alle Akkus in Ordnung")
        setzen("RT_Akku_Thermostat", 25); time.sleep(2)
        pruefen("einer schwach", zustand("RT_Akku_Meldung"), "Thermostat Bad (25 %)")

    print("rt-licht-nachlauf")
    with Regel("test-nachlauf", "rt-licht-nachlauf",
               {"bewegung": "RT_Bewegung_Diele", "licht": "RT_Licht_Diele", "nachlauf": 5}):
        setzen("RT_Licht_Diele", "OFF"); time.sleep(0.5)
        setzen("RT_Bewegung_Diele", "ON"); time.sleep(1.5)
        pruefen("Licht an", zustand("RT_Licht_Diele"), "ON")
        time.sleep(2.5); setzen("RT_Bewegung_Diele", "ON"); time.sleep(3)
        pruefen("verlängert, noch an", zustand("RT_Licht_Diele"), "ON")
        time.sleep(3.5)
        pruefen("nach Nachlauf aus", zustand("RT_Licht_Diele"), "OFF")

ergebnis()
