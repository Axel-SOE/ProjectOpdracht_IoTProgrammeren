# from apgiotboard import led
# from time import sleep
# from random import randint

# secret = randint(1, 64)

# print(secret)

from machine import Pin, ADC
from time import sleep
import random
from apgiotboard import led   # <- pas de modulenaam aan

knop = Pin(22, Pin.IN, Pin.PULL_UP)   # ingedrukt = 0 (test dit!)
draai = ADC(28)

ORANJE = range(2, 8)   # GPIO 2..7 = 6 leds
GROEN = 8
ROOD = 9

def lees_getal():
    """Draaiknop (0-65535) omzetten naar 1 t/m 63."""
    return 1 + draai.read_u16() * 63 // 65536

def toon_binair(getal):
    """Laat getal binair zien op de 6 oranje leds."""
    for i in range(6):
        led(2 + i).value((getal >> i) & 1)

def alles_uit():
    for pin in range(2, 10):
        led(pin).off()

def wacht_op_loslaten():
    while knop.value() == 0:
        sleep(0.05)

while True:                       # elk spel
    geheim = random.randint(1, 63)
    pogingen = 0
    alles_uit()

    while True:                   # elke poging
        gok = lees_getal()
        toon_binair(gok)

        if knop.value() == 0:     # knop ingedrukt = bevestigen
            pogingen += 1
            wacht_op_loslaten()

            if gok == geheim:
                break
            elif geheim < gok:    # geheim getal is lager
                led(ROOD).on()
                led(GROEN).off()
            else:                 # geheim getal is hoger
                led(GROEN).on()
                led(ROOD).off()
        sleep(0.05)

    # Juist geraden: alle leds knipperen
    for _ in range(5):
        for pin in range(2, 10):
            led(pin).on()
        sleep(0.3)
        alles_uit()
        sleep(0.3)

    # Aantal pogingen binair tonen
    alles_uit()
    toon_binair(pogingen)
    sleep(4)
