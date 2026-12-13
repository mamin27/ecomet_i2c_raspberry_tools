# EMC2301 Python I2C API

The EMC2301 controls a PWM fan and reports tachometer speed and device
status.

## Files and initialization

`emc2301.py` contains `EMC2301`; `emc2301_constant.py` defines registers and
fields; `fan_type.py` provides fan-specific tachometer parameters.
The module-level `conf_register_list()` diagnostic returns decoded register
values.

```python
from ecomet_i2c_sensors.emc2301 import emc2301

fan = emc2301.EMC2301(busnum=1)
if fan.self_test() == 0:
    rpm, status = fan.speed()
```

## Python API

| Function | Description and result |
|---|---|
| `self_test()` | Check the product ID; returns `0` when the device responds correctly. |
| `read_register(register)` | Read a named register; returns `(value, status)`. `TACH_READ` may return the raw high/low bytes and status. |
| `write_register(register, bits=None, bit=None, value=None)` | Update named register fields or write a numeric value; returns status. |
| `speed()` | Calculate fan speed in RPM from the tachometer and `fan_type.py` parameters; returns `(rpm, status)`. |
| `fan_kick_up(offset, interval, sum_sample, new_value, time_offset=None)` | Change fan setting and collect RPM samples; returns `(sample_values, sample_times)`. Intended for direct-mode fan control. |
| `productid()`, `manufid()`, `revisionid()` | Read the product, manufacturer, and revision IDs; return `(value, status)`. |
| `conf_register_list()` | Return decoded configuration, fan status, tachometer, and device ID registers. |

Use register/field names from `emc2301_constant.py`. `fan_kick_up` timing
arguments are in seconds and `new_value` is the requested fan setting.

## Example

```python
fan.write_register(register="FAN_SETTING", value=160)
rpm, status = fan.speed()
print(rpm)
```

Example scripts: `python_test_scripts/emc2301/`.
