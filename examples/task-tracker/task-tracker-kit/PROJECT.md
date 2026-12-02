# Personal task tracker

## Purpose and scope

A single person needs a small browser page to capture tasks and see what remains. This is a new application. The kit's sample brief chooses package-only delivery and autonomous execution by the receiving coding agent. All essential product choices are resolved; workspace/tool availability is checked when coding starts.

Use plain HTML, CSS, and JavaScript. Store task data in browser localStorage under the app's own namespaced key. No framework, build pipeline, package manager, network service, account system, analytics, paid dependency, or deployment is needed for the initial scope.

## User journey

Open the page, enter a task title, add it, mark it complete or delete it, filter the list, and reload while retaining saved tasks. Reject blank/whitespace-only titles with a clear message. If saving is unavailable, keep the current session usable and visibly explain that changes may not persist. Render entered titles as text, not executable HTML.

## Visual direction

One calm, readable task list with a strong page heading and a clearly labeled input. Use a neutral background, a restrained blue accent, consistent spacing, visible focus, and legible status text. Favor a comfortable single column over dashboard cards or decorative charts. Preserve readability at 375 px and 1280 px. No fabricated usage metrics, testimonials, or decorative controls.

## Proposed implementation layout

```text
app/index.html   Semantic structure and labeled form
app/styles.css   Layout, typography, responsive and focus styles
app/app.js       Task state, safe rendering, filtering, persistence
README.md        Verified local run instructions and limitations
```

These are **future outputs**, not included files. Tasks can be plain objects with a stable ID, trimmed title, and completion flag. Keep validation, storage, state changes, and rendering understandable without a heavy abstraction layer. Persist changes after add/toggle/delete; keep filter state independent of task data.

## Non-goals and limitations

No multi-user collaboration, cloud sync, due dates, drag/drop, rich text, notifications, AI features, or installer bundle. Browser-local data does not synchronize across devices and can be removed by browser/site-data controls. The app should not store sensitive information. No user-specific source/assets are missing; application implementation has simply not begun.
