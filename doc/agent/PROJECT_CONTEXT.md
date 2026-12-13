# Agent project context

This document records repository facts and decision guidance for future
maintenance. Verify details against current source and device documentation
before relying on them; hardware support and package releases can change.

## Project scope

`ecomet_i2c_raspberry_tools` contains Python I2C sensor/PMU drivers, test and
example scripts, board/platform support, and Free Pascal GUI tools. The Python
library sources are primarily in `ecomet_i2c_sensors/`; sensor-specific API
notes live alongside those drivers. `python_test_scripts/` contains examples
and hardware tests. `fpc/` contains Free Pascal tools.

The shared I2C helpers are in `ecomet_i2c_sensors/i2c.py` and platform
detection is in `ecomet_i2c_sensors/Platform.py`. Many drivers read the active
bus and sensor settings from `~/.comet/config.yaml`.

## Decision guidance

1. **Start from the existing driver.** Check its public methods, constants,
   tests/examples, and adjacent API notes before changing or adding an API.
2. **Preserve hardware contracts.** I2C address, register layout, units,
   measurement timing, bus selection, and status values must come from the
   actual driver or a verified datasheet. Do not infer sensor behavior from a
   similarly named device.
3. **Separate verified support from documentation.** A Python API note is not
   proof that a driver works on every board. Keep compatibility limitations
   explicit in the README and device documentation.
4. **Avoid unrequested hardware actions.** Do not scan buses, write registers,
   or run sensor scripts against physical hardware without explicit user
   authorization and a suitable connected device.
5. **Use proportional validation.** For Python-only edits, use
   `python3 -m py_compile` on changed files and focused checks. No automated
   `test_*.py` suite was found during initial repository review; hardware
   scripts are not substitutes for safe automated unit tests.
6. **Keep documentation aligned.** When adding a driver or API note, link the
   existing note from the README's module list and software-support table.
   Verify relative links and Markdown table column counts after edits.
7. **Verify external facts at decision time.** Query PyPI/TestPyPI for package
   releases rather than treating README version strings as authoritative.
   Check datasheets and hardware compatibility claims before recommending
   production use.
8. **Minimize scope.** Preserve unrelated worktree changes. Do not remove
   bundled libraries, binary artifacts, or user files as cleanup without
   explicit approval.

## Known compatibility notes

- The ZMOD4510 driver loads a bundled shared library from a platform/GCC
  specific directory. The repository currently documents the binary for
  `aarch64` with GCC 14; verify the available library before claiming support
  for another platform.
- The AXP305 and AXP805 API notes state that their current implementations
  reuse AXP209 constants and class naming. Do not claim hardware compatibility
  without verifying register definitions against the relevant datasheet.
- Several test scripts communicate with real I2C devices and can run
  indefinitely or modify sensor state. Inspect their behavior before
  suggesting execution.
- Release metadata checked on 13/12/2026: PyPI stable `0.1.10` and TestPyPI
  `0.1.10.post6`. These are historical observations, not permanent versions;
  query the registries before updating release documentation.

## Repository reference points

- [Project overview and support table](../../README.md)
- [Sensor and board drivers](../../ecomet_i2c_sensors/)
- [Hardware test scripts](../../python_test_scripts/)
- [ZMOD4510 API notes](../../python_test_scripts/zmod4510/zmod4510_python_API.md)
- [Rainfall API notes](../../ecomet_i2c_sensors/rainfall/rainfall_python_IIC.md)
- [Agent customization guide](./CUSTOMIZATION_GUIDE.md)
