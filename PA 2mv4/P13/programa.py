import simplecontroller as sp
import time

dispositivo = sp.Board("/dev/cu.usbserial-110")

dispositivo.pinMode(2, sp.OUTPUT)

while True:
    dispositivo.digitalWrite(2, True)
    time.sleep(1)
    dispositivo.digitalWrite(2, False)
    time.sleep(1)
        