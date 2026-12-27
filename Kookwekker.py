from apgiotboard import get_leds, dial_value, button_pressed, all_leds_off, MAXLED
from time import sleep, time

MINUUT = 60 # seconden in 1 "minuut"; zet op 5 om snel te testen

leds = get_leds() # lijst met led 1 t/m 8
try:
    while True:
        # 1. Tijd instellen: draaiknop = 1 t/m 8 minuten, knop 1 = start
        while not button_pressed(1, until_released=True):
            minuten = dial_value(MAXLED - 1, invert=False) + 1
            for i in range(MAXLED):
                leds[i].value(i < minuten)  # tijd als balk op de leds. Elke led is 1 minuut.
            sleep(0.01)

        # 2. Aftellen: knop 2 = stoppen
        start = time()                           # onthoud wanneer we begonnen (hele seconden)
        afgelopen = False
        while not afgelopen and not button_pressed(2, until_released=True):
            verstreken = time() - start
            resterend = minuten * MINUUT - verstreken
            if resterend <= 0:
                afgelopen = True                 # tijd om
            else:
                aantal = (resterend + MINUUT - 1) // MINUUT   # leds die nog branden
                for i in range(MAXLED):
                    leds[i].value(i < aantal)
            sleep(0.01)

        # 3. Alarm (alleen als de tijd op is): 1 led loopt heen en weer
        if afgelopen:
            positie = 0
            richting = 1
            teller = 0
            while not (button_pressed(1) or button_pressed(2)):   # elke knop stopt het alarm
                teller += 1
                if teller == 10:                 # 10 x 0,01 seconden = 1 stap per 0,1 seconden
                    teller = 0
                    for i in range(MAXLED):
                        leds[i].value(i == positie)
                    if positie == 0:
                        richting = 1
                    elif positie == MAXLED - 1:
                        richting = -1
                    positie += richting
                sleep(0.01)
finally:
    all_leds_off()  # leds uit wanneer het script stopt.