from apgiotboard import led, get_leds, get_color_leds, all_leds_off, dial_value, button_pressed
from time import sleep
from random import randint

ORANJE = get_color_leds('orange')   # 6 leds
ROOD = get_color_leds('red')[0]     # rood = lager
GROEN = get_color_leds('green')[0]  # groen = hoger
ONBOARD = led(0)                    # onboard led = aantal levens

# Binaire tafel 6 oranje leds: 32 16 8 4 2 1

def toon_binair(getal):
    """Toon getal binair op de oranje leds, kleinste bitwaarde op led 3."""
    for oranje_led in ORANJE:
        oranje_led.value(getal % 2)
        getal = getal // 2             # deelt door 2 en gooit de rest weg. Zo schuift de volgende bit naar voren.
    sleep(0.50)

def toon_levens(aantal):
    """Knipper de onboard led één keer per resterend leven."""
    for i in range(aantal):
        ONBOARD.on()
        sleep(1)
        ONBOARD.off()
        sleep(1)

try:
    Levens = 5
    while True:                       # elk spel
        geheim = randint(1, 63)
        print(geheim)
        gok = 0
        all_leds_off()

        while gok != geheim and Levens > 0:   # tot juist of game over
            keuze = dial_value(62, invert=True) + 1   # 1 t/m 63
            toon_binair(keuze)

            if button_pressed(1, until_released=True):
                gok = keuze
                ROOD.value(geheim < gok)
                GROEN.value(geheim > gok)

                if gok != geheim:
                    Levens -= 1
                    print(Levens)
                    toon_levens(Levens)
            ROOD.off()
            GROEN.off()

        if gok == geheim:             # gewonnen: alles knippert
            for i in range(5):        #Knipperd 5 keer
                for led in get_leds():
                    led.on()
                sleep(0.3)
                all_leds_off()
                sleep(0.3)
        else:                         # verloren: rood knippert, oplossing zichtbaar
            all_leds_off()
            toon_binair(geheim)
            for i in range(5):
                ROOD.on()
                sleep(0.3)
                ROOD.off()
                sleep(0.3)
            sleep(2)                  # tijd om het getal te lezen
        exit()

except KeyboardInterrupt:
    print("Spel gestopt. Goodbye! :)")
finally:
    all_leds_off()  #zet alle leds terug uit nadat het script eindigd. Zo staan ze allemaal terug netjes uit wanneer het volgende hoger / lager spel begint. (run / stop)