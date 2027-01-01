from apgiotboard import get_leds, dial_value, MAXLED, all_leds_off, button_pressed
from time import sleep

leds = get_leds()


def toon_leds(aantal, puntmodus):
    """Puntmodus: enkel de gekozen led. Balkmodus: alle leds tot en met die led."""
    for i in range(MAXLED):
        nummer = i + 1  # i begint bij 0, de leds tellen vanaf 1

        if puntmodus:
            aan = nummer == aantal
        else:
            aan = nummer <= aantal

        if aan:
            leds[i].on()
        else:
            leds[i].off()

puntmodus = False
vorige_knop = False

try:
    while True:
        knop = button_pressed(1)
        if knop and not vorige_knop:  # net ingedrukt
            puntmodus = not puntmodus
        vorige_knop = knop

        toon_leds(dial_value(MAXLED, invert=True), puntmodus)
        sleep(0.05)
except KeyboardInterrupt:
    print("Balkmeter gestopt. Goodbye! :)")
finally:
    all_leds_off() #Zet alle leds terug uit als het script wordt beindigd met stop of ctrl + C.