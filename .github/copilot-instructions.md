# Project instructions

- Read [the agent project context](../doc/agent/PROJECT_CONTEXT.md) before making architectural, hardware-support, or release decisions.
- Preserve existing sensor APIs and repository conventions; inspect the target driver and its documentation before changing behavior.
- Do not run physical I2C operations or hardware tests unless the user explicitly requests them and suitable hardware is available.
- Validate Python changes with the narrowest relevant check. This repository has hardware-oriented scripts but no discovered automated `test_*.py` suite.
- Keep user changes intact, avoid unrelated edits, and update the directly related documentation when behavior or support claims change.
- Treat datasheets, device behavior, release registries, and generated/bundled binaries as sources to verify, not assumptions. Cite or link the source for consequential decisions.
- Use [the customization guide](../doc/agent/CUSTOMIZATION_GUIDE.md) when adding agent instructions, skills, or reference content.
