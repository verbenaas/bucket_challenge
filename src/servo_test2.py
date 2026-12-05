from servo import Servo
from machine import Pin, PWM
from time import sleep, sleep_ms

pwm = PWM(Pin("D8"), freq=50)
servo = Servo(pwm, 1600, 8250)

# Sichere Grenzen fuer den Test (Bereich der Bibliothek: 0 bis 1024)
POS_MIN = 300
POS_MAX = 700
SCHRITT = 10      # kleiner = langsamer
PAUSE_MS = 20     # Wartezeit pro Schritt
DURCHGAENGE = 5   # wie oft hin und her

try:
    servo.goto(POS_MIN)
    sleep(2)  # in Startposition fahren

    for i in range(DURCHGAENGE):
        # vorwaerts
        for pos in range(POS_MIN, POS_MAX + 1, SCHRITT):
            servo.goto(pos)
            sleep_ms(PAUSE_MS)
        # rueckwaerts
        for pos in range(POS_MAX, POS_MIN - 1, -SCHRITT):
            servo.goto(pos)
            sleep_ms(PAUSE_MS)
finally:
    servo.free()  # Servo wird auch bei Abbruch (Strg+C) losgelassen