#!/usr/bin/env python3

import sys
import logging
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from ecomet_i2c_sensors.zmod4510 import ZMOD4510, ZMODStatus
from ecomet_i2c_sensors.zmod4510.zmod4510_constant import (
    ZMOD4510_ADDRESS,
    WARMUP_CYCLES,
    STABILITY_TOLERANCE,
    STABILITY_WINDOW,
)

print(sys.version)
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(name)-12s %(levelname)-8s %(message)s",
    datefmt="%m-%d %H:%M:%S",
    filename="zmod4510.log",
    filemode="w",
)

# Bus comes from ~/.comet/config.yaml key i2c.smb inside ZMOD4510.
# Do not pass busnum; that argument is discarded when the file loads.
sensor = ZMOD4510(log_level=logging.INFO)
sensor.logger = logging.getLogger("ecomet_i2c_sensors.zmod4510.zmod4510")


def report(message):
    sensor.logger.info(message)
    print(message)


def fail(message):
    sensor.logger.error(message)
    print(message, file=sys.stderr)


def stability_spread_percent(samples):
    if len(samples) < STABILITY_WINDOW:
        return None

    window = samples[-STABILITY_WINDOW:]
    fields = (
        lambda sample: sample.o3_ppb,
        lambda sample: sample.no2_ppb,
        lambda sample: sample.fast_aqi,
        lambda sample: sample.epa_aqi,
    )
    spreads = []
    for get_value in fields:
        values = [get_value(sample) for sample in window]
        mean = sum(values) / len(values)
        if mean == 0:
            spreads.append(0 if max(values) == min(values) else float("inf"))
        else:
            spreads.append((max(values) - min(values)) / abs(mean) * 100)
    return max(spreads)


def is_stable(samples):
    spread = stability_spread_percent(samples)
    return spread is not None and spread <= STABILITY_TOLERANCE


exit_code = 1
try:
    report("Start logging ...")
    report(
        f"I2C bus {sensor.busnum} from ~/.comet/config.yaml, "
        f"sensor address 0x{ZMOD4510_ADDRESS:02X}"
    )
    if not sensor.start():
        raise RuntimeError(f"Failed to start sensor on bus {sensor.busnum}.")
    report(
        f"Sensor started. Warm-up is {WARMUP_CYCLES} samples, "
        f"then readings until the spread of the last {STABILITY_WINDOW} "
        f"is at most {STABILITY_TOLERANCE:g}%, followed by their average."
    )

    samples = []
    for cycle in range(1, WARMUP_CYCLES + 1):
        data = sensor.get_data()
        if data.status == ZMODStatus.DAMAGE:
            fail(f"Damaged during warm-up {cycle}/{WARMUP_CYCLES}.")
            break
        if data.status not in (ZMODStatus.STABILIZATION, ZMODStatus.OK):
            fail(f"Unknown status {data.status} during warm-up {cycle}/{WARMUP_CYCLES}.")
            break
        # An early OK is still inside the configured warm-up window.
        report(f"Warm-up {cycle}/{WARMUP_CYCLES}")
    else:
        index = 0
        while True:
            index += 1
            data = sensor.get_data()
            if data.status != ZMODStatus.OK:
                name = data.status
                try:
                    name = ZMODStatus(data.status).name
                except ValueError:
                    pass
                fail(f"Sample {index} is {name}, not OK.")
                break
            samples.append(data)
            spread = stability_spread_percent(samples)
            spread_text = "--" if spread is None else f"{spread:.2f}%"
            report(
                f"Sample {index}  O3: {data.o3_ppb:.2f} ppb | "
                f"NO2: {data.no2_ppb:.2f} ppb | "
                f"Fast AQI: {data.fast_aqi} | EPA AQI: {data.epa_aqi} | "
                f"Current spread (last {STABILITY_WINDOW}): {spread_text}"
            )
            if is_stable(samples):
                report(
                    f"Stable after {index} readings "
                    f"(spread of last {STABILITY_WINDOW} at most "
                    f"{STABILITY_TOLERANCE:g}%)."
                )
                break

        if is_stable(samples):
            stable_samples = samples[-STABILITY_WINDOW:]
            n = float(len(stable_samples))
            report(
                "Average  "
                f"O3: {sum(s.o3_ppb for s in stable_samples) / n:.2f} ppb | "
                f"NO2: {sum(s.no2_ppb for s in stable_samples) / n:.2f} ppb | "
                f"Fast AQI: {sum(s.fast_aqi for s in stable_samples) / n:.2f} | "
                f"EPA AQI: {sum(s.epa_aqi for s in stable_samples) / n:.2f}"
            )
            exit_code = 0

except KeyboardInterrupt:
    fail("Stopped.")
except RuntimeError as exc:
    fail(str(exc))
finally:
    sensor.stop()

sys.exit(exit_code)
