# HDC1080 Python I2C API

The HDC1080 measures temperature and relative humidity.

## Files and initialization

`hdc1080.py` contains `HDC1080`; `hdc1080_constant.py` defines its registers
and configuration fields.
The module-level `register_list()` and `measure_list()` functions provide
register and measurement diagnostics.

```python
from ecomet_i2c_sensors.hdc1080 import hdc1080

sensor = hdc1080.HDC1080(busnum=1)
temperature, humidity, status = sensor.both_measurement()
```

## Python API

| Function | Description and result |
|---|---|
| `self_test()` | Check sensor communication and identity. |
| `read_register(register, bits=None)` | Read a named register or selected fields. |
| `write_register(register, bits=None)` | Write a register or set named fields. |
| `write_mert_invoke(register)` | Start a temperature or humidity conversion. |
| `both_measurement()` | Read temperature and humidity in sequence; returns `(°C, %RH, status)`. |
| `measure_temp()` | Read temperature; returns `(°C, status)`. |
| `measure_hmdt()` | Read relative humidity; returns `(%RH, status)`. |
| `sw_reset()` | Issue a software reset. |
| `battery()` | Read the low-supply indicator. |
| `serial()` | Read the sensor serial identifier. |
| `manufacturer()` | Read the manufacturer identifier. |
| `deviceid()` | Read the device identifier. |
| `register_list()` | Return a dictionary of decoded configuration and device IDs. |
| `measure_list()` | Return temperature/humidity readings and a combined status code. |

Measurement and ID methods report their operation status as the final tuple
element. Configuration field names are defined in `hdc1080_constant.py`.

## Example

```python
temperature, humidity, status = sensor.both_measurement()
if status == 0:
    print("{:.2f} °C, {:.2f} %RH".format(temperature, humidity))
```

Example script: `python_test_scripts/hdc1080/hdc1080_i2c_test.py`.
