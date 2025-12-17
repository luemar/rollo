#!/usr/bin/python3
from gpiozero import Button, DigitalOutputDevice, LED
from time import sleep, time
import logging
import schedule
from functools import partial

logging.basicConfig(filename='/home/pi/mylog1.log', filemode='w',\
                    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',\
                    level=logging.INFO)
logging.info('rollo.py gestarted')

SWITCH_PIN = 12

def automatisch_fahren_re_auf(motor):
    start_time = time()
    logging.info('>>> START: rollo re automatisch hochfahren')
    motor.on()
    logging.info('Motor re_auf fährt auf - sleeping 18.5s')
    sleep(18.5)
    motor.off()
    elapsed = time() - start_time
    logging.info(f'Motor re_auf,  elapsed time: {elapsed:.2f}s')
    print('rollo re automatisch hochgefahren')
    logging.info('<<< END: rollo re automatisch hochgefahren')

def automatisch_fahren_re_ab(motor):
    start_time = time()
    logging.info('>>> START: rollo re automatisch herunterfahren')
    motor.on()
    logging.info('Motor re_ab fährt ab  - sleeping 18.5s')
    sleep(18.5)
    motor.off()
    elapsed = time() - start_time
    logging.info(f'Motor re_ab,  elapsed time: {elapsed:.2f}s')
    print('rollo re automatisch heruntergefahren')
    logging.info('<<< END: rollo re automatisch heruntergefahren')

def automatisch_fahren_li_auf(motor):
    start_time = time()
    logging.info('>>> START: rollo li automatisch hochfahren')
    motor.on()
    logging.info('Motor li_auf fährt auf  - sleeping 18.5s')
    sleep(18.5)
    motor.off()
    elapsed = time() - start_time
    logging.info(f'Motor li_auf, elapsed time: {elapsed:.2f}s')
    print('rollo li automatisch hochgefahren')
    logging.info('<<< END: rollo li automatisch hochgefahren')

def automatisch_fahren_li_ab(motor):
    start_time = time()
    logging.info('>>> START: rollo li automatisch herunterfahren')
    motor.on()
    logging.info('Motor li_ab fährt ab  - sleeping 18.5s')
    sleep(18.5)
    motor.off()
    elapsed = time() - start_time
    logging.info(f'Motor li_ab, elapsed time: {elapsed:.2f}s')
    print('rollo li automatisch heruntergefahren')
    logging.info('<<< END: rollo li automatisch heruntergefahren')

def zeitgeschaltet_hochfahren(motor_1, motor_2, switch):
    start_time = time()
    print('Hochfahren Funktion aufgerufen')
    logging.info('=' * 60)
    logging.info('>>> START: ZEITGESCHALTET HOCHFAHREN')
    logging.info('=' * 60)

    if switch.is_pressed:
        print('Switch pressed')
        logging.info('Switch pressed')

        # Motor 1 (links auf)
        logging.info('Motor 1 li_auf fährt zeitgesteuert hoch, 18.2s')
        motor_1.on()
        sleep(18.2)
        motor_1.off()
        logging.info('Motor 1 li_auf zeitgesteuert hochgefahren')

        # Motor 2 (rechts auf)
        logging.info('Motor 2 re_auf fährt zeitgesteuert hoch, 18.5s')
        motor_2.on()
        sleep(18.5)
        motor_2.off()
        logging.info('Motor 2 re_auf zeitgesteuert hochgefahren')

        elapsed = time() - start_time
        print('rollos zeitgeschaltet hochgefahren')
        logging.info(f'Rollos zeitgeschaltet hochgefahren - total elapsed time: {elapsed:.2f}s')
    else:
        print('switch aus')
        logging.info('Switch NOT pressed - skipping hochfahren')

    logging.info('<<< END: ZEITGESCHALTET HOCHFAHREN')
    logging.info('=' * 60)

def zeitgeschaltet_runterfahren(motor_1, motor_2):
    #start_time = time()
    print('Runterfahren Funktion aufgerufen')
    logging.info('=' * 60)
    logging.info('>>> START: ZEITGESCHALTET RUNTERFAHREN')
    logging.info('=' * 60)

    # Motor 1 (links ab)
    logging.info('Motor 1 li_ab fährt zeitgesteuert herunter, 17.0s')
    motor_1_start = time()
    motor_1.on()
    sleep(17.5)
    motor_1.off()
    motor_1_elapsed = time() - motor_1_start
    logging.info(f'Motor 1 li_ab zeitgesteuert heruntergefahrenlapsed time: {motor_1_elapsed:.2f}s')

    # Motor 2 (rechts ab)
    logging.info('Motor 2 re_ab fährt zeitgesteuert herunter, 16.5s')
    motor_2_start = time()
    motor_2.on()
    sleep(16.9)
    motor_2.off()
    motor_2_elapsed = time() - motor_2_start
    logging.info(f'Motor 2 zeitgesteuert heruntergefahren, elapsed time: {motor_2_elapsed:.2f}s')

    print('rollos zeitgeschaltet runtergefahren')
    logging.info('<<< END: ZEITGESCHALTET RUNTERFAHREN')
    logging.info('=' * 60)

def main():
    links_manuell_auf = Button(26)
    links_manuell_zu = Button(4)
    motor_li_ab = DigitalOutputDevice(23)
    motor_li_auf = DigitalOutputDevice(18)

    rechts_manuell_auf = Button(5)
    rechts_manuell_zu = Button(27)
    motor_re_auf = DigitalOutputDevice(24)
    motor_re_ab = DigitalOutputDevice(25)

    links_auto_auf = Button(19, hold_time = 1)
    links_auto_zu = Button(6, hold_time = 1)
    rechts_auto_auf = Button(22, hold_time = 1)
    rechts_auto_zu = Button(17, hold_time = 1)

    switch = Button(SWITCH_PIN, pull_up=False)

    print('main gestarted')
    logging.info('main gestarted')

    links_manuell_auf.when_pressed = lambda: (motor_li_auf.on(), print("li_auf_on"), logging.info('rollo li manuell auf on'))
    links_manuell_auf.when_released = lambda: (motor_li_auf.off(), print("li_auf_of"), logging.info('rollo li manuell auf off'))
    links_manuell_zu.when_pressed = lambda: (motor_li_ab.on(), print("li_ab_on"), logging.info('rollo li manuell ab on'))
    links_manuell_zu.when_released = lambda: (motor_li_ab.off(), print("li_ab_off"), logging.info('rollo  manuell ab off'))
    rechts_manuell_auf.when_pressed = lambda: (motor_re_auf.on(), print("re_auf_on"), logging.info('rollo re manuell auf on'))
    rechts_manuell_auf.when_released = lambda: (motor_re_auf.off(), print("re_auf_off"), logging.info('rollo re manuell auf off'))
    rechts_manuell_zu.when_pressed = lambda: (motor_re_ab.on(), print("re_ab_on"), logging.info('rollo re manuell ab on'))
    rechts_manuell_zu.when_released = lambda: (motor_re_ab.off(), print("re_ab_off"), logging.info('rollo re manuell off'))

    links_auto_auf.when_held = lambda: automatisch_fahren_li_auf(motor_li_auf)
    links_auto_zu.when_held = lambda: automatisch_fahren_li_ab(motor_li_ab)
    rechts_auto_auf.when_held = lambda: automatisch_fahren_re_auf(motor_re_auf)
    rechts_auto_zu.when_held = lambda: automatisch_fahren_re_ab(motor_re_ab)

    #hochfahren
    schedule.every().day.at("08:44").do(zeitgeschaltet_hochfahren, motor_li_auf, motor_re_auf, switch)
    #runterfahren
    schedule.every().day.at("21:45").do(zeitgeschaltet_runterfahren, motor_li_ab, motor_re_ab)

    logging.info('Schedule configured: Hochfahren at 08:44, Runterfahren at 21:45')

    print('init abgeschlossen')
    logging.info('init abgeschlossen - entering main loop')

    while True:
        schedule.run_pending()
        sleep(1)

if __name__ == "__main__":
    main()
