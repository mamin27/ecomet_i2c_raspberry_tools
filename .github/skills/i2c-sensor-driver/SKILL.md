---
name: i2c-sensor-driver
description: "Use when adding, modifying, documenting, or debugging Python I2C sensor or PMU drivers in this repository. Covers driver APIs, registers, bus/configuration handling, hardware-safe validation, examples, and README links."
---

# I2C sensor driver workflow

Use this workflow for changes to a sensor or PMU driver. Read
[the project context](../../../doc/agent/PROJECT_CONTEXT.md) before making
hardware-support or compatibility claims.

## Procedure

1. Inspect the target driver, constants, package `__init__.py`, nearby test or
   example scripts, API notes, and related `~/.comet/config.yaml` handling.
2. Confirm register addresses, units, timing, valid ranges, and status values
   from the implementation and a verified datasheet. Do not copy assumptions
   from a similar device.
3. Keep changes consistent with nearby drivers. Preserve existing public APIs
   unless the task explicitly asks to change them; update all relevant callers
   when an API does change.
4. Make hardware operations explicit and bounded where possible. Do not scan
   I2C buses, write hardware registers, or run device scripts without explicit
   user authorization and a suitable device.
5. Add or update focused tests when they can run without physical hardware.
   Otherwise validate statically and state that hardware behavior remains
   unverified.
6. Run `python3 -m py_compile` on changed Python files and any applicable
   focused tests. Do not treat a syntax check as proof of hardware support.
7. Update the sensor API notes and link them in the README module list and
   Python driver table. Verify local Markdown links and table column counts.

## Completion checklist

- Driver behavior and public API match the documented behavior.
- Hardware assumptions and platform limitations are stated, not implied.
- No physical I2C operation was run without permission.
- Focused validation passes, or remaining hardware-dependent validation is
  clearly reported.
- Directly related documentation and README links are current.
