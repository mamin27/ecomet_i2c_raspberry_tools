# ecomet_i2c_raspberry_tools

**Last modification:** 13/12/2026
**Contributor:** Marian Minar

**Don't forget to add a star if you are satisfied with the software!**

[![Star this repository](python_test_scripts/display/images/star.png)](https://github.com/mamin27/ecomet_i2c_raspberry_tools)

<a href="https://www.buymeacoffee.com/scQ8LwgTBt"><img src="https://img.buymeacoffee.com/button-api/?text=Buy me a coffee&emoji=&slug=scQ8LwgTBt&button_colour=5F7FFF&font_colour=ffffff&font_family=Cookie&outline_colour=000000&coffee_colour=FFDD00" /></a>

**X:** [News and statuses](https://x.com/mminar7)

**NEW! SourceForge.net:**
* Oscilloscope-like application **eCScope** for Raspberry PI 3+ (32bit Raspbian) based on INA260 chips and built with the Ecomet-i2c-sensors Python library.

[![Download eCScope](https://a.fsdn.com/con/app/sf-download-button)](https://sourceforge.net/projects/ecomet-i2c-raspberry-tools/files/latest/download)

Project eCScope was created to show progress in development. Insert the #eCScope keyword into the issue section.

**PyPI package:** [ecomet-i2c-sensors](https://pypi.org/project/ecomet-i2c-sensors/)

**Latest stable release (PyPI):** [0.1.11](https://pypi.org/project/ecomet-i2c-sensors/0.1.11/) (14/12/2026)
- Add ZMOD4510 chip - NO2 and O3 monitoring + AQI
- Add RainSensor DFRobot SEN0575
- Add Chirp Moisture Sensor
- Add interface into RockChip Chip (BPI_P2_PRO)
- HDC1080 expand .comet/config.yaml file, add init functionality accurance of measuremnt, heating, mode
- SN-GCJA5 & TSL25911 fix for not installed status
- PCA9632 expand .comet/config.yaml file, add address variable for chip #1
- HDC1080 fix issue when IC' not installed
- Fix TSL25911 driver and function self_test

**New features**

* Wind speed sensor build by eComet Ltd. - measurement of wind speed
* Wind arrow sensor build by eComet Ltd. - measurement of wind arrow (direction)

```sh
pip install ecomet-i2c-sensors
```
**Latest test release (TestPyPI):** [0.1.10.post6](https://test.pypi.org/project/ecomet-i2c-sensors/0.1.10.post6/) (14/09/2026)

***0.1.11 (14/12/2026)***
- Add ZMOD4510 chip - NO2 and O3 monitoring + AQI
- Add RainSensor DFRobot SEN0575
- Add Chirp Moisture Sensor
- Add interface into RockChip Chip (BPI_P2_PRO)
- HDC1080 expand .comet/config.yaml file, add init functionality accurance of measuremnt, heating, mode
- SN-GCJA5 & TSL25911 fix for not installed status
- PCA9632 expand .comet/config.yaml file, add address variable for chip #1
- HDC1080 fix issue when IC' not installed
- Fix TSL25911 driver and function self_test

```sh
pip3 install -r requirements.txt --user
pip3 install --index-url https://test.pypi.org/simple ecomet-i2c-sensors==0.1.10.post6
```

**Wiki Hardware prototypes boards:** [link](https://github.com/mamin27/ecomet_i2c_raspberry_tools/wiki)

**Scope:**
The Driver for I2C Chip maintenance from **Raspberry PI 1B+** and above and **AllWinner CPU**. This code tools contains python & free pascal code focused to I2C communication of raspberry pi with IOT modules.
* tested at Raspberry PI 1B+, 3B+, 4B+, 4CM
* tested at AllWinner CPU H616, mangopi MCore-H616, Orange PI Zero2
* tested at Olimex A10

**Current CHIP maintained:**
* [AMS-ScioSense](https://www.sciosense.com/) AS3935
* [AMS-OSRAM](https://ams.com/en/tsl25911) TSL25911
* EEPROM Chip
  24c01,24c02,24c04,24c08,24c16,24c32,24c64,24c128,24c256,24c512,24c1024
* [eComet Ltd.](https://www.linkedin.com/company/104175903) PIC12F1822, MCP3221
* [Measurement Specialties, TE Connectivity](https://www.te.com/) MS5637,HTU21D
* [Microchip](https://ww1.microchip.com/downloads/en/DeviceDoc/2301.pdf) EMC2301, MCP3221
* [NXP Semiconductor](https://www.nxp.com/)
  PCA9632 (could be modified for PCA9624,PCA9635PW,PCA9685,PCA9955B,PCA9956B)
  PCA9557
* [Panasonic](https://na.industrial.panasonic.com/products/sensors/air-quality-gas-flow-sensors/lineup/laser-type-pm-sensor/series/123557/model/123559) SN-GCJA5
* [Renesas](https://www.renesas.com/eu/en) ISL28022, [ZMOD4510 datasheet](https://www.renesas.com/en/document/dst/zmod4510-datasheet)
* [Sensirion](https://sensirion.com/) SGP40
* [Solomon Systech](https://www.solomon-systech.com/) SSD1309
* [Texas Instruments](https://www.ti.com/)
  HDC1080,PCA9557,INA226,INA260
* [X-Powers](http://www.x-powers.com/en.php) AXP209, AXP305, AXP805


**List of modules:**

* [AS3935](https://www.sciosense.com/as3935-franklin-lightning-sensor-ic/) -> Franklin Lightning Sensor
* [AXP209](ecomet_i2c_sensors/axp209/AXP209.PDF) -> PMU (Power Management Unit) Sensor
* [AXP305](ecomet_i2c_sensors/axp305/axp305_python_IIC.md) -> Power-management controller (driver currently reuses AXP209 definitions)
* [AXP805](ecomet_i2c_sensors/axp805/axp805_python_IIC.md) -> Power-management controller (driver currently reuses AXP209 definitions)
* [EEPROM module](ecomet_i2c_sensors/eeprom/documentation/eeprom_IIC.md) -> EEPROM read/write 24cXXX chips
* [EMC2301 module](fpc/emc2301/emc2301_IIC.md) -> Fan controller with a PWM fan driver
* [HDC1080 module](fpc/hdc1080/hdc1080_IIC.md) -> High Accuracy Digital Humidity Sensor with Temperature Sensor
* [HTU21D module](ecomet_i2c_sensors/htu21/htu21_python_IIC.md) -> Digital Relative Humidity sensor with Temperature output, calculation of Dew Point
* [INA226,INA260 module](ecomet_i2c_sensors/ina260/ina260_python_IIC.md) -> Precision Digital Current and Power Monitor With Low-Drift, Precision Integrated Shunt
* [ISL2802x module](ecomet_i2c_sensors/isl2802x/isl2802x_python_IIC.md) -> Voltage, current, shunt-voltage, and power monitor
* [MCP3221 module](ecomet_i2c_sensors/mcp3221/mcp3221_python_IIC.md) -> Low-Power 12-Bit A/D Converter
* [MS5637 module](ecomet_i2c_sensors/ms5637/ms5637_python.IIC.md) ->  Ultra-compact micro altimeter. Integrated digital pressure sensor (24 bit ΔΣ ADC), Operating range: 300 to 1200 mbar, -40 to +85 °C
* [PCA9557 module](ecomet_i2c_sensors/pca9557/pca9557_python.IIC.md) -> Remote8-Bit I2C and SMBusLow-PowerI/O ExpanderWith Reset andConfigurationRegisters
* [PCA9632 module](fpc/pca9632/pca9632_IIC.md) -> 4-bit Fm+ I2C-bus low power LED driver (could be used for motor control)
* [SGP40 module](ecomet_i2c_sensors/sgp40/sgp40_python_IIC.md) -> Indoor Air Quality Sensor for VOC Measurements
* [SN-GCJA5](ecomet_i2c_sensors/sn_gcja5/sn_gcja5_python_IIC.md) -> Laser Type PM Sensor
* [SEN0575 rainfall sensor](ecomet_i2c_sensors/rainfall/rainfall_python_IIC.md) -> Rainfall sensor with tipping-bucket measurements
* [SSD1306 module](ecomet_i2c_sensors/ssd1306/ssd1306_python.IIC.md) -> SSD1306 is a single-chip CMOS OLED/PLED driver with controller for organic / polymer light emitting
diode dot-matrix graphic display system.
* [TSL25911](ecomet_i2c_sensors/tsl2591/tsl2591_python_IIC.md) -> Ambient Light Sensor
* [ZMOD4510 datasheet](https://www.renesas.com/en/document/dst/zmod4510-datasheet) -> Indoor air-quality sensor with ozone, nitrogen dioxide, and AQI readings ([Python API](python_test_scripts/zmod4510/zmod4510_python_API.md))
* WIND-SPEED01 -> Wind speed sensor - **!NEW!**
* WIND-ARROW01 -> Wind arrow sensor - **!NEW!**

**Software for Chips:**

| Chip            | Python 3 driver | FPC GUI  | Hardware Board | Contributor Notes            | Planned work                   | Requestor Interests           |
| --------------- |:---------------:|:--------:|:--------------:|:----------------------------:|:------------------------------:|:-----------------------------:|
| AS3935 | [yes](ecomet_i2c_sensors/as3935/as3935_python_IIC.md) | no | | | | |
| AXP209 | [yes](ecomet_i2c_sensors/axp209/axp209_python_IIC.md) | no | [A10 Olimex](https://www.olimex.com/Products/OLinuXino/A10/open-source-hardware) | Only partially implemented [pdf](ecomet_i2c_sensors/axp209/AXP209.PDF) | | |
| AXP305 | [yes](ecomet_i2c_sensors/axp305/axp305_python_IIC.md) | no | | Driver reuses AXP209 register definitions; verify compatibility with hardware | | |
| AXP805 | [yes](ecomet_i2c_sensors/axp805/axp805_python_IIC.md) | no | | Driver reuses AXP209 register definitions; verify compatibility with hardware | | |
| EEPROM 24cXXX   |[yes](ecomet_i2c_sensors/eeprom/documentation/eeprom_IIC.md)|    no    |[I01](https://github.com/mamin27/ecomet_i2c_raspberry_tools/wiki/_display_current_board),[I02](https://github.com/mamin27/ecomet_i2c_raspberry_tools/wiki/_fan_board),[I03](https://github.com/mamin27/ecomet_i2c_raspberry_tools/wiki/_temp_hmd_board),[I04](https://github.com/mamin27/ecomet_i2c_raspberry_tools/wiki/_temp_hmd_pressure_board)| currently tested at 24c01,24c04,24c08,24c16,24c32,24c64                  |                        |                               |
| EMC2301         |[yes](ecomet_i2c_sensors/emc2301/emc2301_python_IIC.md)|[yes](fpc/emc2301/emc2301_IIC.md)|[I02](https://github.com/mamin27/ecomet_i2c_raspberry_tools/wiki/_fan_board)|                  |    |  add EMC2302-05 chips in design                             |
| HDC1080         |[yes](ecomet_i2c_sensors/hdc1080/hdc1080_python_IIC.md)|[yes](fpc/hdc1080/hdc1080_IIC.md)|[I03](https://github.com/mamin27/ecomet_i2c_raspberry_tools/wiki/_temp_hmd_board),[I04](https://github.com/mamin27/ecomet_i2c_raspberry_tools/wiki/_temp_hmd_pressure_board)|                  |    |                               |
| HTU21D          |[yes](ecomet_i2c_sensors/htu21/htu21_python_IIC.md)|    no    |[I03](https://github.com/mamin27/ecomet_i2c_raspberry_tools/wiki/_temp_hmd_board),[I04](https://github.com/mamin27/ecomet_i2c_raspberry_tools/wiki/_temp_hmd_pressure_board)|                              |       |                               |
| INA226, INA260  |[yes](ecomet_i2c_sensors/ina260/ina260_python_IIC.md)|    yes    |[I01](https://github.com/mamin27/ecomet_i2c_raspberry_tools/wiki/_display_current_board) | | | |
| ISL2802x  | [in progress](ecomet_i2c_sensors/isl2802x/isl2802x_python_IIC.md) | no | | | | |
| MCP3221  | [yes](ecomet_i2c_sensors/mcp3221/mcp3221_python_IIC.md) | no | | | | |
| MS5637          |[yes](ecomet_i2c_sensors/ms5637/ms5637_python.IIC.md)|    no    |[I04](https://github.com/mamin27/ecomet_i2c_raspberry_tools/wiki/_temp_hmd_pressure_board)|                  | | |
| PCA9557         |[yes](ecomet_i2c_sensors/pca9557/pca9557_python.IIC.md)|    no    |[I01](https://github.com/mamin27/ecomet_i2c_raspberry_tools/wiki/_display_current_board)|  | | |
| PCA9632         |[yes](ecomet_i2c_sensors/pca9632/pca_9632_python_IIC.md)|[yes](fpc/pca9632/pca9632_IIC.md)|[I04](https://github.com/mamin27/ecomet_i2c_raspberry_tools/wiki/_temp_hmd_pressure_board)|                  |                               |                               |
| SN-GCJA5 | [yes](ecomet_i2c_sensors/sn_gcja5/sn_gcja5_python_IIC.md) | no | | | | |
| SGP40 | [yes](ecomet_i2c_sensors/sgp40/sgp40_python_IIC.md) | no | | | | |
| SEN0575 rainfall | [yes](ecomet_i2c_sensors/rainfall/rainfall_python_IIC.md) | no | | | | |
| SSD1306 |[yes](ecomet_i2c_sensors/ssd1306/ssd1306_python.IIC.md)| no |[I01](https://github.com/mamin27/ecomet_i2c_raspberry_tools/wiki/_display_current_board) | | | |
| TSL25911 | [yes](ecomet_i2c_sensors/tsl2591/tsl2591_python_IIC.md) | no | | Fix low lux light issue | | |
| ZMOD4510 | [yes](python_test_scripts/zmod4510/zmod4510_python_API.md) | no | | Bundled shared library currently available for aarch64 with GCC 14 | | |
| **!NEW!** WIND_SPEED01 | yes [check](wiki/common/support.md) | no | | | | |
| **!NEW!** WIND_ARROW01 | yes [check](wiki/common/support.md) | no | | | | |



**Setting of config file for ecomet-i2c-sensors python library:**

Library is looking in directory **~/.comet** for file config.yaml that contains i2c parameters for custom linux distribution and I2C EEPROM memory setting.
Here is a example of config file content:

```sh
comet@orangepizero2:~/.comet $ cat config.yaml
--- # The I2C config file

i2c:
    smb: i2c-3              # set bus i2c-1
    smb_detect: 0..3        # list of monitored smb bus by i2cdetect 
    eeprom:
      #ic: '24c256'
      #slaveaddr: 0x57 # for eeprom (main i2c address)
      ic: '24c02'
      slaveaddr: 0x50
      writestrobe: 26       # hold pin low to write to eeprom
    sensor:
      ms5637:
        pressure:
          { min: 600, max: 1300 }   # accepted only values in interval min..max
      sn_gcja5:
        PM1_0:
          { min: 0, max: 1200 }     # accepted only values in interval min..max
        PM2_5:
          { min: 0, max: 1200 }     # accepted only values in interval min..max
        PM10:
          { min: 0, max: 1200 }     # accepted only values in interval min..max
      hdc1080:
          { measure_mode: 'only',           # 'only' (individual measurement), 'both' (measurement in sequence)
            heating: 'disable',             # 'disable', 'enable'
            temperature_resolution: '14',   # '11','14' bit
            humidity_resolution: '14'       # '8','11','14' bit
          }
      pca9632:
          { address1: 0x62 }                # IC1 address
```

| Parameter | Sub-parameter | Description | Example value |
|---|---|---|---|
| `smb` | | Name of the active I2C bus in `/dev` | `i2c-1` |
| `smb_detect` | | I2C buses monitored by `i2c_ecomet_detect` | `0..1` |
| `eeprom` | | EEPROM configuration section | |
| | `ic` | EEPROM chip model | `'24c01'` |
| | `slaveaddr` | EEPROM I2C address | `0x50` |
| | `writestrobe` | GPIO pin used as the EEPROM write-strobe signal | `26` |
| `sensor` | | Configuration section for individual sensors | |
| | `ms5637.pressure` | Accepted pressure range | `{ min: 600, max: 1300 }` |
| | `sn_gcja5.PM1_0`, `PM2_5`, `PM10` | Accepted particulate-matter ranges | `{ min: 0, max: 1200 }` |
| | `hdc1080` | Measurement mode, heater, temperature and humidity resolutions | See the YAML example above |
| | `pca9632.address1` | I2C address of PCA9632 chip 1 | `0x62` |

**Note: Currently only one eeprom chip could be added.**

**Alternative command for I2C chip detection:**

Here is alternative command to i2cdetect for detection of active I2C chips at I2C bus:
***i2c_ecomet_detect.py***

``` python
pi@raspberrypi:~/ecomet_i2c_raspberry_tools/bin $ python3 i2c_ecomet_detect.py
3.9.9 (main, Jan 16 2022, 22:51:22)
[GCC 11.2.0]
ecomet.Board_Platform: INFO     Start logging ...
ecomet.Board_Platform: INFO     Board platform: RASPBERRY_PI 4B:1.4
ecomet.Board_Platform: INFO     Number of I2C buses at the board: 2
ecomet_i2c_sensors.platform.i2c_platform: INFO     >>> Testing at bus: 0
ecomet_i2c_sensors.platform.i2c_platform: INFO     No Chip connected
ecomet_i2c_sensors.platform.i2c_platform: INFO     >>> Testing at bus: 1
ecomet_i2c_sensors.platform.i2c_platform: INFO     Default bus number: 1
ecomet_i2c_sensors.platform.i2c_platform: INFO     Identified Slaves Chips: 0xc:0x1a:0x2f:0x40:0x50:0x51:0x52:0x53:0x54:0x55:0x56:0x57:0x62:0x70:0x76
```
 
**Requestor Interests:**
If you would like to reqest some new feature or add some new Chip at the development list let me know by adding issue or by email.
