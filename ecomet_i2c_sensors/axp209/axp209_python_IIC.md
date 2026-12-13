# AXP209 Python I2C API

The AXP209 driver exposes power-input, ADC, battery, and GPIO2 controls.

## Files and initialization

`axp209.py` contains `AXP209`; `axp209_constant.py` contains register and
field definitions.

```python
from ecomet_i2c_sensors.axp209 import axp209

pmu = axp209.AXP209(busnum=1)
print(pmu.battery_voltage)
pmu.gpio2_output = True
```

## Python API

| Function or property | Description and result |
|---|---|
| `close()` | Close the I2C device. |
| `gpio2_output` | Write-only property; assign a truthy value to enable GPIO2 output, or a false value to disable it. |
| `adc_enable1`, `adc_enable2` | Read or write the corresponding ADC enable flags. |
| `vbus_current_limit` | Read the VBUS current-limit setting or set it with a value. |
| `power_input_status` | Return decoded power-input status flags. |
| `power_operating_mode` | Return decoded power/battery operating flags. |
| `battery_current_direction` | Return whether current is flowing into or out of the battery. |
| `battery_exists`, `battery_charging` | Properties returning battery-presence and charging state. |
| `battery_current_adc_enable`, `acin_voltage_adc_enable`, `acin_current_adc_enable` | Read the corresponding ADC-enable flags. |
| `vbus_voltage_adc_enable`, `vbus_current_adc_enable`, `aps_voltage_adc_enable` | Read the corresponding ADC-enable flags. |
| `ts_pin_adc_function_enable`, `apx209_internal_temperature_monitoring_adc_enable` | Read the TS-pin and internal-temperature ADC flags. |
| `gpio0_adc_function_enable`, `gpio1_adc_function_enable` | Read the GPIO ADC-function flags. |
| `battery_voltage`, `battery_charge_current`, `battery_discharge_current` | Properties returning voltage in mV and current in mA. |
| `internal_temperature` | Property returning PMIC temperature in °C. |
| `battery_gauge` | Property returning battery gauge percentage, or `-1` when unavailable. |
| `read_register(register)` | Read a named register; returns `(value, status)`. |
| `write_register(register, data)` | Write a named register; returns status. |

ADC, status, and battery accessors are properties; read them without
parentheses. Settable properties accept assignment (for example
`pmu.vbus_current_limit = "500 mA"`; accepted values are `900 mA`,
`500 mA`, `100 mA`, and `no limit`). The current `gpio2_output` setter
references an unqualified flag class and may fail with `NameError`.

## Example

```python
voltage_mv = pmu.battery_voltage
charging = pmu.battery_charging
```

Example script: `python_test_scripts/axp209/axp209_i2c_test.py`.
