# Proposed setup — unexecuted

The kit has no app code or installed dependencies. These instructions are for the receiving coding agent after activation.

1. Read the existing workspace instructions and inspect available commands/browser tools.
2. Build the three files under `app/` using native browser APIs. No runtime package installation is planned.
3. Serve `app/` on a local HTTP origin using an available static server. If Python 3 is already available, a proposed command from the project root is:

```text
python -m http.server 8000 --bind 127.0.0.1 --directory app
```

Then use `http://127.0.0.1:8000` for browser checks. Inspect availability first; if the environment uses another Python launcher or already provides a local server, record and use that supported command. The command has not been run for this unimplemented app.

4. Use an isolated browser profile for tests. Exercise the full input → stored state → rendered output journey and reload at the same origin. Do not clear unrelated browser data.
5. Prefer an existing browser tool. Add Playwright only if execution needs it and setup is permitted; otherwise disclose unrun browser checks. An optional axe-core scan supplements keyboard/visual checks. No installation is part of kit preparation.

## Tool decisions

- Existing editor/shell/browser: planned reuse after capability discovery.
- Graphify: skipped; no substantial existing codebase needs mapping.
- Unslop/Impeccable: skipped initially; use the concrete visual direction and bounded review. Consider one helper later only for an observed UI problem.
- Context7/React skills: skipped; native browser APIs suffice and React is outside the chosen stack.
- Accounts, API keys, paid services: none planned.

## Primary references

Checked 2026-12-02. These support the proposed design; they do not establish that this application has passed tests.

- [MDN localStorage](https://developer.mozilla.org/en-US/docs/Web/API/Window/localStorage): persistence is origin-specific, access can fail, and file-URL behavior is not a reliable basis for this app. Use a stable local HTTP origin and handle storage errors.
- [MDN textContent](https://developer.mozilla.org/en-US/docs/Web/API/Node/textContent): render entered titles through text-oriented DOM operations rather than treating them as HTML.
- [Python http.server](https://docs.python.org/3/library/http.server.html): documents the optional local server command and its bind/directory arguments. This is a development-only serving option.
