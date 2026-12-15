from machine import ADC
from time import sleep
from apgiotboard import led, MAXLED   

leds = []
for n in range(2, MAXLED + 2):
    leds.append(led(n))

knop = ADC(28)

while True:
    aantal = knop.read_u16() * (MAXLED + 1) // 65536

    for i in range(MAXLED):
        if i < aantal:
            leds[i].on()
        else:
            leds[i].off()

    sleep(0.05)