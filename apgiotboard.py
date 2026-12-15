"""Module for using the AP Graduate IoT board in a more userfriendly way.
Hardware:
GPIO  Hardware
2-9   led1-led8
10    button 2
22    button 1
25    led0 (on raspberry pi)

ADC   Hardware
4     temperature sensor (on raspberry pi)
28    turn knob
"""
from machine import Pin


MAXLED=8 # constant indicating the highest led number


def led(n):
    """Return the led on pin number n."""
    return Pin(n, Pin.OUT)


# The code in the if-statement is only executed when this file is run as script,
# not when imported as a module. It makes it easy to quickly test the functions.
if __name__ == '__main__':
    from time import sleep
    led(2).on()
    sleep(3)
    led(2).off()
