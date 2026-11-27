"""Prüft Meter Reading: Original und korrigierte Fassung im Vergleich."""
import time
from templatetest import Regel, Pause, setzen, zustand, pruefen, ergebnis

with Pause("rt-impulse"):          # Laborregel auf denselben Items
    for template in ("ohrt-meterReading", "rt-meter-korrigiert"):
        print(template)
        setzen("RT_Impulse_Roh", "NULL"); setzen("RT_Impulse_Gesamt", "NULL")
        with Regel("test-meter", template, {"meter": "RT_Impulse_Roh",
                                            "total": "RT_Impulse_Gesamt"}):
            for wert in (10, 15, 3):
                setzen("RT_Impulse_Roh", wert); time.sleep(1.5)
            pruefen("Summe nach 10, 15, 3", zustand("RT_Impulse_Gesamt"), "18.0")

ergebnis()
