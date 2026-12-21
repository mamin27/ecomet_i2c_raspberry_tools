#!/usr/bin/python3

import sys
print (sys.version)
from  ecomet_i2c_sensors.sgp40 import sgp40
from  ecomet_i2c_sensors.hdc1080 import hdc1080
from ecomet_i2c_sensors.sgp40.sgp40_constant import (
    STABILITY_TOLERANCE,
    STABILITY_WINDOW,
    WARMUP_CYCLES,
)
import logging
from time import sleep


def stability_spread_percent(values):
    if len(values) < STABILITY_WINDOW:
        return None

    window = values[-STABILITY_WINDOW:]
    mean = sum(window) / len(window)
    if mean == 0:
        return 0.0 if max(window) == min(window) else None

    return (max(window) - min(window)) / mean * 100.0


def is_stable(values):
    spread = stability_spread_percent(values)
    return spread is not None and spread <= STABILITY_TOLERANCE

#set IICbus elativeHumidity(0-100%RH)  temperature(-10~50 centigrade)
sgp40=sgp40.SGP40()
sens = hdc1080.HDC1080()

logging.basicConfig(level=logging.INFO,  # change level looging to (INFO, DEBUG, ERROR)
                    format='%(asctime)s %(name)-12s %(levelname)-8s %(message)s',
                    datefmt='%m-%d %H:%M',
                    filename='sgp40.log',
                    filemode='w')
console = logging.StreamHandler()
console.setLevel(logging.DEBUG)
formatter = logging.Formatter('%(name)-12s: %(levelname)-8s %(message)s')
console.setFormatter(formatter)
logging.getLogger('').addHandler(console)
sgp40._logger = logging.getLogger('ecomet.spg40')
sgp40._logger.info('Start logging ...')


def read_hdc_environment(sensor):
    temp, temp_ret = sensor.measure_temp()
    hmdt, hmdt_ret = sensor.measure_hmdt()
    return temp, hmdt, temp_ret + hmdt_ret


(temp,hmdt, ret) = read_hdc_environment(sens)
if ret != 0:
    sgp40._logger.error('HDC1080 measurement failed')
    sys.exit(1)

#If you want to modify the environment parameters, you can do so
#elativeHumidity(0-100%RH)  temperature(-10~50 centigrade)
sgp40.set_envparams(relative_humidity = hmdt,temperature_c = temp)
sgp40._logger.info('temp: %.2f hmdt: %.2f'%(temp,hmdt))

sgp40._logger.info(
    'Waiting until raw VOC measurements start producing data (%d seconds)...',
    WARMUP_CYCLES,
)

raw_values = []
valid_raw_measurements = 0
while True:
    (temp,hmdt, ret) = read_hdc_environment(sens)
    if ret == 0:
        sgp40.set_envparams(relative_humidity = hmdt,temperature_c = temp)
        sgp40._logger.debug('temp: %.2f hmdt: %.2f'%(temp,hmdt))
    else:
        sgp40._logger.error('HDC1080 measurement failed; reusing previous compensation values')

    raw = sgp40.measure_raw()
    if raw >= 0:
        sgp40._logger.info('Raw value: %d'%(raw))
        valid_raw_measurements += 1
        if valid_raw_measurements <= WARMUP_CYCLES:
            sgp40._logger.info(
                'Waiting: raw warm-up %d/%d',
                valid_raw_measurements,
                WARMUP_CYCLES,
            )
            sleep(1)
            continue

        raw_values.append(raw)
        spread = stability_spread_percent(raw_values)
        spread_text = '--' if spread is None else f'{spread:.2f}%'
        sgp40._logger.info(
            'Current spread (last %d raw readings): %s',
            STABILITY_WINDOW,
            spread_text,
        )
        if is_stable(raw_values):
            stable_values = raw_values[-STABILITY_WINDOW:]
            average = sum(stable_values) / len(stable_values)
            sgp40._logger.info(
                'Stable after %d readings (average raw value: %.2f)',
                len(raw_values),
                average,
            )
            break
    else:
        sgp40._logger.error('Raw value read/CRC failed')
    sleep(1)
