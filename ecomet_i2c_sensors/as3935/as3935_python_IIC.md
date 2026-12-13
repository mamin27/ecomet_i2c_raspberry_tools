# AS3935 Python I2C API

The AS3935 detects lightning and reports interrupt cause, estimated distance,
and strike energy.

## Files and initialization

`as3935.py` contains `AS3935`; `as3935_constant.py` contains register and
bit-field definitions. The class uses the configured default I2C bus unless
`busnum` is supplied.

```python
from ecomet_i2c_sensors.as3935 import as3935

sensor = as3935.AS3935(busnum=1)
sensor.power_up()
sensor.set_indoors()
sensor.set_tuning_caps(64)
```

`location=1` selects indoor mode; other values select outdoor mode.
Capacitance is in pF and is quantized to 8 pF steps. `disturber=0` disables
disturber detection; other values enable it.

## Python API

| Function or property | Description and result |
|---|---|
| `manual_cal(capacitance, location, disturber)` | Power up and configure location, disturber detection, IRQ output, and antenna tuning. |
| `power_up()`, `power_down()` | Enable or power down the sensor; power-up also calibrates its internal RC oscillators. |
| `cal_RCO()` | Run oscillator calibration; returns the register-write status. |
| `set_indoors()`, `set_outdoors()` | Select the analog front-end mode; return write status. |
| `set_tuning_caps(capVal)` | Set antenna tuning capacitance in 8 pF increments, up to 120 pF. |
| `disturber_en()`, `disturber_dis()` | Enable or mask disturber interrupts. |
| `get_interrupt_src()` | Return `0` unknown, `1` lightning, `2` disturber, or `3` noise too high. |
| `reset` (property) | Reset the sensor to its preset defaults; returns write status. |
| `set_lco_fdiv(fdiv)` | Select the LCO output divider (0–3). |
| `set_irq_output_source(irqSelect)` | Select the oscillator signal routed to IRQ. |
| `get_lightning_distKm()` | Return estimated distance in km; `99` indicates out of range. |
| `get_strike_energy_raw()` | Return the decoded strike-energy value. |
| `set_min_strikes(minStrk)` | Set the reporting threshold; returns the selected value (1, 5, 9, or 16 strikes). |
| `clear_statistics()` | Clear the lightning strike counter. |
| `get_noise_floor_lv1()`, `set_noise_floor_lv1(nfSel)` | Read or set the noise-floor threshold (0–7). |
| `get_watchdog_threshold()`, `set_watchdog_threshold(wdth_lvl)` | Read or set the watchdog threshold. |
| `get_spike_rejection()`, `set_spike_rejection(srej_lvl)` | Read or set spike-rejection level (0–15). |
| `print_all_regs()` | Log the main register values and strike energy. |
| `read_register(register)` | Read a named register; returns `(byte_value, status)`. |
| `write_register(register, data)` | Write a named register; returns status (`0` on success). |

Most configuration helpers log status and return `None`; see the method
description above for the methods that return a value.
`manual_cal()` currently calls legacy method names that are not defined on
the class; configure the sensor with the individual methods until that is
corrected. `set_lco_fdiv()` also currently ignores its `fdiv` argument.

## Example

```python
interrupt = sensor.get_interrupt_src()
if interrupt == 1:
    print(sensor.get_lightning_distKm(), sensor.get_strike_energy_raw())
```

Example script: `python_test_scripts/as3935/as3935_test_script.py`.
