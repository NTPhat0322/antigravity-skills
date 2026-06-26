---
trigger: glob
globs:
  - .agents/commands/**/*.md
description: "Design rules for Cursor project commands under .agents/commands"
---
# Command design rules

- **Commands orchestrate only.** No review checklists, fix logic, or business rules — those belong in agents or skills.
- **Readable top-to-bottom in under a minute.** If it is not, extract to agents.
- **Shared multi-step logic goes in an agent, not copy-pasted.** If a new workflow is a flag variation, make it a `--flag` on the existing one.
- **Every workflow ends with a verifiable outcome** — a report, a file, a test result, a commit hash. "Done" is not verifiable.
- **Challenge before adding.** Does this duplicate an existing workflow? Could it be a flag instead?
