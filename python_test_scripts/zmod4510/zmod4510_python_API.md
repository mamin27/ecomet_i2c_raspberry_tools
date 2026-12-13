# ZMOD4510 Python API notes

The sensor implementation is included in the repository under
`ecomet_i2c_sensors/zmod4510`. This page documents the API calls and data
fields used by `zmod4510_i2c_test.py`.

The shared library is stored at
`ecomet_i2c_sensors/zmod4510/lib/<platform>_<gcc-version>/libzmod4510.so`,
where `platform` is detected automatically from the machine architecture and
`gcc_ver` is set in `ecomet_i2c_sensors/zmod4510/zmod4510_config.py`. Change
only `gcc_ver` there to select a different compiler build.

## Initialization and lifecycle

```python
from ecomet_i2c_sensors.zmod4510 import ZMOD4510, ZMODStatus

sensor = ZMOD4510(logger=logger)
if not sensor.start():
    raise RuntimeError("Failed to start sensor.")
```

`start()` starts the sensor and should be checked for a false result. The
test script calls `stop()` in a `finally` block to stop the sensor on normal
exit, interruption, or error.

## Reading data

`get_data()` returns an object with a `status` and, for an `OK` result,
`o3_ppb`, `no2_ppb`, `fast_aqi`, and `epa_aqi` fields. The script handles
these `ZMODStatus` members:

| Status | Meaning in the test script |
|---|---|
| `STABILIZATION` | Sensor is warming up. |
| `OK` | Log ozone and nitrogen-dioxide values and both AQI values. |
| `DAMAGE` | Report a damaged sensor. |
| Other values | Report an unknown status. |

Example:

```python
data = sensor.get_data()
if data.status == ZMODStatus.OK:
    print(data.o3_ppb, data.no2_ppb, data.fast_aqi, data.epa_aqi)
```

The accompanying test repeatedly reads data until interrupted with
Ctrl+C, then calls `stop()`. It writes logs to `zmod4510.log`.
