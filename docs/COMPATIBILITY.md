# Capability-based compatibility

LoopTillDone targets portable behavior. Compatibility claims must be backed by actual runs in a specific product, model, and tool configuration.

| Environment capability | What the workflow can deliver |
| --- | --- |
| Text only, no URL reading | User pastes START.md; agent interviews, plans, and produces prompts and named documentation sections |
| URL reading, no shell/files | Agent reads START.md and creates a planning package; implementation remains unexecuted |
| Workspace and shell | Agent can implement for build-now delivery, or prepare kit files without executing planned app phases |
| File creation and archive support | Agent can assemble and inspect a project ZIP kit with local instructions and a starting prompt |
| Browser plus workspace | Agent can additionally inspect interaction and visual behavior |
| External repeat-execution runner | Potential unattended multi-session operation, requiring a separately tested integration |

ChatGPT, Gemini, and Claude are product/model families. Their names alone do not prove filesystem, browser, installation, or repeated-execution capabilities. Determine those from the current session. The web chat experience and a coding agent are different environments.

## Entry files

- [AGENTS.md format](https://agents.md/) provides a common place for coding-agent instructions.
- [Claude Code's memory documentation](https://code.claude.com/docs/en/memory) describes project instruction files. The small CLAUDE.md in this repository points back to the shared core.
- [Gemini CLI's context documentation](https://geminicli.com/docs/cli/gemini-md/) describes GEMINI.md and configurable context file names. Our GEMINI.md is also a small pointer.

Automatic discovery varies by host and configuration. The root README provides an agent-entry pointer to START.md. A root URL alone begins the intake when no other task is specified; an explicit startup sentence improves clarity. Confirm the agent actually read START.md before execution. A remote reader receiving only START.md does not need any optional template to start correctly.

For an existing application, keep protocol files separate from application rules. Add a short pointer to existing instruction files only if the user's adoption request authorizes that edit, preserving current content.

## Execution limits

An instruction file expresses a workflow. It cannot grant unavailable tools, bypass approvals, guarantee persistence, wake an ended session, or enforce a budget mechanically. A future runner could enforce counters and state transitions, but would need real integrations and tests. This prototype relies on agent compliance and observable evidence.

When a session ends, handoff is a valid outcome; claiming that unattended work continues is not. The new agent should receive the protocol version, brief, state, current phase prompt, handoff, and relevant evidence, then inspect the actual workspace before acting.

## Upgrading from the initial draft

The original Prompt Loop v0.1 draft used `.prompt-loop/`. LoopTillDone v0.4 defaults to `.looptilldone/`. Preserve existing project records and resume in their actual directory, set `record_dir`, and record any migration. Populate the new workflow and brief revision fields from actual records; preserve task attempts and pending approvals. Revalidate only behavior affected by the protocol change. Do not edit a saved v0.1 transcript to make it appear to have run v0.4.

v0.3 introduced delivery choice independently of coding control mode. For older active execution records, infer build_now from actual ongoing implementation and record the inference. Ask if intent is unclear. Do not reinterpret an old text-only capability fallback as a ZIP request. A new kit gets kit_ready; its starting prompt records the explicit build_now transition and rechecks current tools/permissions.
