# Working in LoopTillDone

This repository contains a workflow protocol, not a new agent runtime.

When asked to use the workflow for another project, read [START.md](START.md) fully and apply it in the user's target workspace. When asked to maintain this repository, edit the protocol and supporting material; do not start interviewing the maintainer about an unrelated application.

Keep START.md independently usable. Keep platform adapters thin and avoid duplicating the core rules. Respect the host's instructions and the target project's existing conventions. Do not overwrite another project's AGENTS.md, CLAUDE.md, or GEMINI.md during adoption; propose or make only authorized additive edits.

For changes, check internal links, state/example consistency, autonomy boundaries, interruption recovery, and the scenarios in [evals/SCENARIOS.md](evals/SCENARIOS.md). Label manual walkthroughs separately from actual agent runs. Do not claim a model/provider is supported merely because the Markdown looks portable.
