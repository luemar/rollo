#!/usr/bin/python3
from gpiozero import Button, DigitalOutputDevice

from signal import pause
from time import sleep
import logging

#logging.basicConfig(filename='/home/pi/mylog2.log', filemode='w',level=logging.$


links_manuell_auf = Button(26)
links_manuell_zu = Button(4)
links_auto_auf = Button(19, hold_time = 1)
links_auto_zu = Button(6, hold_time = 1)

motor_li_ab = DigitalOutputDevice(23)
motor_li_auf = DigitalOutputDevice(18)


rechts_manuell_auf = Button(5)
rechts_manuell_zu = Button(27)
rechts_auto_auf = Button(22, hold_time = 1)
rechts_auto_zu = Button(17, hold_time = 1)

motor_re_auf = DigitalOutputDevice(24)
motor_re_ab = DigitalOutputDevice(25)

#rolladen li ab
motor_re_ab.on()
print('motor_li_ab')
sleep(16.5)
motor_li_ab.off()


