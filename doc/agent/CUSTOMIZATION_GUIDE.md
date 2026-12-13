# Agent instructions, skills, and reference content

This repository uses VS Code Copilot customization. Keep agent guidance
versioned with the project and make it useful to future contributors.

## Instructions

Use `.github/copilot-instructions.md` for concise, always-applicable rules.
Keep it actionable and brief. Put detailed project facts in `doc/agent/` and
link to them rather than duplicating them in the instruction file.

## Skills

Use a project skill only for a repeatable, specialized workflow that an agent
should load on demand (for example, adding a new I2C sensor driver). Store it
at `.github/skills/<skill-name>/SKILL.md`. The skill directory and YAML
frontmatter `name` must match; add a specific `description` that tells the
agent when to use it. Keep the procedure focused, and move longer reference
material into linked files in the skill directory or `doc/agent/`.

The repository's [I2C sensor driver skill](../../.github/skills/i2c-sensor-driver/SKILL.md)
provides a concrete example.

Do not create a skill for general project facts or one-off tasks; those belong
in the project context or normal documentation.

## Custom agents

Use `.github/agents/<name>.agent.md` for a focused persona that users can
select in Copilot Chat or that another agent can invoke. Give it a clear
description and a bounded role. This repository's
[I2C sensor maintainer agent](../../.github/agents/i2c-sensor-maintainer.agent.md)
is an example; keep general project rules in the shared instructions rather
than duplicating them in every agent.

## Reference content

Store durable repository knowledge, decision records, and contributor
reference material in `doc/agent/`. Prefer facts that influence future
implementation choices: hardware compatibility, API contracts, test safety,
platform limitations, release verification, and links to canonical source.
Include a date or source for facts that can become stale, and update or remove
them when they are no longer true.

`.content` is not a standard VS Code Copilot customization type or discovery
location. If another tool or local workflow uses a `.content` directory, treat
its files as source material and link or summarize the verified, durable facts
here; do not assume Copilot will load it automatically.

## Choosing where information belongs

| Information | Location |
|---|---|
| Rules that apply to nearly every repository task | `.github/copilot-instructions.md` |
| Repeatable, specialized agent workflow | `.github/skills/<name>/SKILL.md` |
| Selectable, focused Copilot persona | `.github/agents/<name>.agent.md` |
| Project architecture, verified constraints, and durable decision context | `doc/agent/` |
| Task-specific output or transient notes | Do not add to permanent agent guidance |
