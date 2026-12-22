from apgiotboard import get_leds, dial_value, MAXLED, all_leds_off, button_pressed
from time import sleep

leds = get_leds()

punt = False
vorige_knop = False

try:
    while True:
        knop = button_pressed(1)
        if knop and not vorige_knop:   # net ingedrukt
            punt = not punt
        vorige_knop = knop
        aantal = dial_value(MAXLED, invert=False)

        for i in range(MAXLED):
            if punt:
                aan = i == aantal - 1  # alleen de gekozen led
            else:
                aan = i < aantal       # alle leds tot en met de gekozen led

            if aan:
                leds[i].on()
            else:
                leds[i].off()
        sleep(0.5)
except KeyboardInterrupt:
    print("Balkmeter gestopt. Goodbye! :)")
finally:
    all_leds_off()  # wordt uitgevoerd als je op Stop of Ctrl+C drukt