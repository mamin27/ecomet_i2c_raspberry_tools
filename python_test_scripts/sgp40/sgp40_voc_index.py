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
    if any(value <= 0 for value in values[-STABILITY_WINDOW:]):
        return None

    window = values[-STABILITY_WINDOW:]
    mean = sum(window) / len(window)
    if mean == 0:
        return 0.0 if max(window) == min(window) else None

    return (max(window) - min(window)) / mean * 100.0


def is_stable(values):
    spread = stability_spread_percent(values)
    return spread is not None and spread <= STABILITY_TOLERANCE


def read_hdc_environment(sensor):
    temp, temp_ret = sensor.measure_temp()
    hmdt, hmdt_ret = sensor.measure_hmdt()
    return temp, hmdt, temp_ret + hmdt_ret

#set IICbus elativeHumidity(0-100%RH)  temperature(-10~50 centigrade)
sgp = sgp40.SGP40()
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
sgp._logger = logging.getLogger('ecomet.spg40')
sgp._logger.info('Start logging ...')

(temp,hmdt, ret) = read_hdc_environment(sens)
if ret != 0:
    sgp._logger.error('HDC1080 measurement failed')
    sys.exit(1)

#If you want to modify the environment parameters, you can do so
#elativeHumidity(0-100%RH)  temperature(-10~50 centigrade)
sgp.set_envparams(relative_humidity = hmdt,temperature_c = temp)
sgp._logger.info('temp: %.2f hmdt: %.2f'%(temp,hmdt))

#set Warm-up time
sgp._logger.info(
    'Please wait %d seconds for the VOC algorithm initial blackout...',
    WARMUP_CYCLES,
)
begin_ret = sgp.begin(WARMUP_CYCLES)
if begin_ret != 0:
    sgp._logger.error('SGP40 warm-up/self-test failed')
    sys.exit(1)

sgp._logger.info(
    'Readings continue until the spread of the last %d valid VOC indexes '
    'is at most %.2f%%, followed by their average.',
    STABILITY_WINDOW,
    STABILITY_TOLERANCE,
)

voc_indexes = []
waiting_reported = False
while True:
    (temp,hmdt, ret) = read_hdc_environment(sens)
    if ret == 0:
        sgp.set_envparams(relative_humidity = hmdt,temperature_c = temp)
        sgp._logger.debug('temp: %.2f hmdt: %.2f'%(temp,hmdt))
    else:
        sgp._logger.error('HDC1080 measurement failed; reusing previous compensation values')

    idx = sgp.get_voc_index()
    if idx >= 0:
        if idx == 0:
            if not waiting_reported:
                sgp._logger.info(
                    'VOC index is in its initial blackout period; collecting starts at index 1.'
                )
                waiting_reported = True
            sleep(1)
            continue

        sgp._logger.info('Voc index : %d  [%s]'%(idx, sgp.index_to_explanation(index = idx)))
        voc_indexes.append(idx)
        spread = stability_spread_percent(voc_indexes)
        spread_text = '--' if spread is None else f'{spread:.2f}%'
        sgp._logger.info(
            'Current spread (last %d valid readings): %s',
            STABILITY_WINDOW,
            spread_text,
        )
        if is_stable(voc_indexes):
            stable_indexes = voc_indexes[-STABILITY_WINDOW:]
            average = sum(stable_indexes) / len(stable_indexes)
            sgp._logger.info(
                'Stable after %d readings (average VOC index: %.2f)',
                len(voc_indexes),
                average,
            )
            break
    else:
        sgp._logger.error('VOC index read/CRC failed')
    sleep(1)
