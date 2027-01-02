from apgiotboard import led, get_leds, get_color_leds, all_leds_off, dial_value, button_pressed, toon_aantal
from time import sleep
from random import randint

ORANJE = get_color_leds('orange')   # 6 leds
ROOD = get_color_leds('red')[0]     # rood = lager
GROEN = get_color_leds('green')[0]  # groen = hoger

# Binaire tafel 6 oranje leds: 32 16 8 4 2 1

def toon_binair(getal):
    """Toon getal binair op de oranje leds, kleinste bitwaarde op led 3."""
    for oranje_led in ORANJE:
        oranje_led.value(getal % 2)
        getal = getal // 2             # deelt door 2 en gooit de rest weg. Zo schuift de volgende bit naar voren.
    sleep(0.50)

try:
    while True:                       # Elk spel
        geheim = randint(1, 63)
        print(geheim)
        gok = 0
        Pogingen = 0

        while gok != geheim:   # tot het juist is
            keuze = dial_value(62, invert=True) + 1   # 1 t/m 63
            toon_binair(keuze)
            ROOD.off()
            GROEN.off()

            if button_pressed(2):     # geen zin meer, dus het spel sluit hier af. 'Finally' wordt nog altijd netjes uitgevoerd.
                exit()

            if button_pressed(1, until_released=True):
                gok = keuze
                Pogingen += 1
                ROOD.value(geheim < gok)
                GROEN.value(geheim > gok)


        for i in range(5):            # Gewonnen: alle leds knipperen samen 5 keer
            for led in get_leds():
                led.on()
            sleep(0.3)
            all_leds_off()
            sleep(0.3)

        sleep(1)                      # Korte pauze voor het tellen
        toon_aantal(Pogingen)
        sleep(2)                      # Even wachten tot het nieuwe spel

except KeyboardInterrupt:
    print("Spel gestopt. Goodbye! :)")
finally:
    all_leds_off() # zet alle leds terug uit nadat het script eindigd. Zo staan ze allemaal terug netjes uit wanneer het volgende hoger / lager spel begint. (run / stop)