from apgiotboard import get_leds, dial_value, MAXLED, all_leds_off
from time import sleep

leds = get_leds()

all_leds_off()

try:
    while True:
        aantal = dial_value(MAXLED, invert=False)

        for i in range(MAXLED):
            if i < aantal:
                leds[i].on()
            else:
                leds[i].off()
        sleep(0.1)
finally:
    all_leds_off()  # wordt uitgevoerd als je op Stop of Ctrl+C drukt