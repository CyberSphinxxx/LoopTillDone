# Build and launch plan

## v0.4 — instruction prototype

Use the files in this repository as the first reviewable version. Keep the core dependency-free and software-first. Start with one small new project and one existing-codebase change. Validate intake, phase prompts, both delivery choices, both coding modes, evidence, and resume behavior before expanding the tool catalog.

## Pilot — observe actual runs

Run the [evaluation scenarios](../evals/SCENARIOS.md) in the specific ChatGPT/agent, Gemini/CLI, and Claude/Code environments you want to support. Capture product, model, date, enabled tools, mode, sanitized transcript excerpts, artifacts, and results. Repeat key scenarios to observe variability. A manual read-through is not a provider compatibility test.

Track:

- Requirements completed with evidence / total in-scope requirements.
- Unnecessary questions, missed required questions, and violated phase gates.
- False completion or installation claims; any occurrence fails that scenario.
- Recovery success after interruption and after switching agents.
- Tools installed, tools actually used, and installation failures.
- Time and cost only when observed; otherwise record unavailable.
- User rating of deliverable usefulness and ease of reviewing progress.

Compare against a baseline prompt such as "Build this project and test it" using comparable tasks and available tools. Test optional Graphify/Unslop integrations separately so their effects do not obscure the core workflow's behavior. Do not claim superiority from a single curated example.

## v0.5 — improve from evidence

Shorten rules that agents ignore or that cause excessive questions. Live-test the included quick-fix and task-tracker examples, then add tested recipes for APIs and existing-codebase features. Consider optional skill packages only after the portable core works. Introduce schema validation or a small runner if actual failures show that instruction compliance is insufficient.

## Later — enforceable execution

A runner could provide validated state transitions, permission policies, task retry/time/cost counters, provider adapters, and event logs. This is code, infrastructure, and ongoing maintenance. Decide whether the value justifies it rather than describing Markdown as an enforceable runtime.

Non-software recipes can reuse the core with appropriate research, writing, design, and source-verification criteria.

## GitHub repository and release preparation

Repository: [CyberSphinxxx/LoopTillDone](https://github.com/CyberSphinxxx/LoopTillDone), public, default branch `main`.

1. Keep source files and dotfiles at the repository root. Keep user-generated project kits and local scratch assets outside the protocol repository. The checked-in task-tracker demo is an intentional exception, with expanded sources and a rebuild/check script.
2. Select a project license before tagging a stable release; license selection is currently open.
3. Verify that an agent receiving the root URL follows the README pointer to START.md. Keep the copy/paste START.md fallback.
4. Add one sanitized real run demonstrating checkpoint mode and one demonstrating autonomous mode. Label untested providers and tools clearly.
5. Tag the tested protocol version and offer a version-specific file link for reproducible runs. Keep a change log when modifying behavior.

The repository contains an instruction prototype; live compatibility claims remain subject to the pilot runs above.
