# HTU21 Python I2C API

The HTU21D measures temperature and relative humidity and can calculate dew
point.

## Files and initialization

`htu21.py` contains `HTU21`; `htu21_constant.py` defines registers and
configuration fields. Module-level `register_list()` and `measure_list()`
functions provide register and measurement diagnostics.

```python
from ecomet_i2c_sensors.htu21 import htu21

sensor = htu21.HTU21(busnum=1)
temperature, status = sensor.measure_temp()
```

## Python API

| Function | Description and result |
|---|---|
| `sw_reset()` | Issue a software reset. |
| `battery()` | Read the low-supply indicator. |
| `read_register(register)` | Read a named register; returns `(value, status)`. |
| `write_register(register, bits)` | Write named register fields; returns status. |
| `measure_temp()` | Measure temperature; returns `(°C, status)`. |
| `measure_hmdt()` | Measure relative humidity; returns `(%RH, status)`. |
| `dew_point()` | Calculate dew point; returns `(°C, status)`. |
| `register_list()` | Return a dictionary of decoded user-register settings. |
| `measure_list()` | Return temperature, humidity, dew point, and a combined status code. |

Use field names from `htu21_constant.py` when configuring the user register.

## Example

```python
temperature, status = sensor.measure_temp()
humidity, status = sensor.measure_hmdt()
dew_point, status = sensor.dew_point()
```

Example script: `python_test_scripts/htu21_i2c_test.py`.
