"""MicroPython-Test fuer Nano ESP32 und MG996R.
Signal an D9 / GPIO18. Servo extern mit passenden 5 V versorgen.
Masse von Netzteil, Servo und Nano verbinden.
Zuerst ohne Gestaenge mit 'm' die Mittelstellung pruefen.
"""

from machine import Pin, PWM
from time import sleep_ms
from math import sin, pi

SIGNAL_GPIO = 18  # Physischer Anschluss D9 am Nano ESP32
MITTE_US = 1500
AUSSCHLAG_US = 50  # Kleine Startbewegung. Erst nach mechanischem Test erhoehen.
ZYKLEN = 5
ZYKLUS_MS = 4000  # Einmal hin und zurueck in vier Sekunden
SCHRITT_MS = 20


def main():
    if not (1000 <= MITTE_US - AUSSCHLAG_US
            <= MITTE_US <= MITTE_US + AUSSCHLAG_US <= 2000):
        raise ValueError("Pulsbereich muss zwischen 1000 und 2000 us liegen.")
    if ZYKLEN < 1 or ZYKLUS_MS < 1000 or SCHRITT_MS < 10:
        raise ValueError("Ungueltige Testdauer.")

    print("m = Mittelstellung, p = fuenf langsame Pendelbewegungen")
    auswahl = input("Modus waehlen und Enter druecken: ").strip().lower()
    if auswahl not in ("m", "p"):
        print("Test beendet.")
        return

    servo = None
    try:
        servo = PWM(Pin(SIGNAL_GPIO), freq=50, duty_ns=MITTE_US * 1000)
        sleep_ms(1000)

        if auswahl == "m":
            input("Mitte wird gehalten. Enter beendet den Test: ")
        else:
            print("Pendeltest. Mit Strg+C abbrechen.")
            schritte = max(1, ZYKLUS_MS // SCHRITT_MS)
            for zyklus in range(ZYKLEN):
                print("Durchlauf", zyklus + 1, "von", ZYKLEN)
                for schritt in range(1, schritte + 1):
                    phase = 2 * pi * schritt / schritte
                    puls_us = round(MITTE_US + AUSSCHLAG_US * sin(phase))
                    servo.duty_ns(puls_us * 1000)
                    sleep_ms(SCHRITT_MS)
            servo.duty_ns(MITTE_US * 1000)
            sleep_ms(500)
            print("Pendeltest abgeschlossen.")

    except KeyboardInterrupt:
        print("Test abgebrochen.")
    finally:
        if servo is not None:
            servo.deinit()
        Pin(SIGNAL_GPIO, Pin.OUT, value=0)
        print("Steuersignal aus. Servo kann jetzt frei beweglich sein.")


main()
