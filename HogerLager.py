from apgiotboard import get_leds, get_color_leds, all_leds_off, dial_value, button_pressed
from time import sleep
from random import randint

ORANJE = get_color_leds('orange')   # 6 leds
ROOD = get_color_leds('red')[0]     # rood = lager
GROEN = get_color_leds('green')[0]  # groen = hoger

# Binaire tafel 6 oranje leds: 32 16 8 4 2 1

def toon_binair(getal):
    """Toon getal binair op de oranje leds, kleinste bit op led 3."""
    for ld in ORANJE:
        ld.value(getal % 2)
        getal = getal // 2

try:
    while True:                       # elk spel
        geheim = randint(1, 63)
        print(geheim)
        pogingen = 0
        gok = 0
        all_leds_off()

        while gok != geheim:          # tot het juist is
            keuze = dial_value(62, invert=False) + 1   # 1 t/m 63
            toon_binair(keuze)

            if button_pressed(1, until_released=True):
                gok = keuze
                pogingen += 1
                ROOD.value(geheim < gok)
                GROEN.value(geheim > gok)
            sleep(1)
            ROOD.off()
            GROEN.off()

        for i in range(5):            # gewonnen: alles knippert
            for ld in get_leds():
                ld.on()
            sleep(0.3)
            all_leds_off()
            sleep(0.3)
        exit()

        # toon_binair(pogingen)         # aantal pogingen, mischien later
        # sleep(4)
except KeyboardInterrupt:
    print("Spel gestopt. Goodbye! :)")
finally:
    all_leds_off()