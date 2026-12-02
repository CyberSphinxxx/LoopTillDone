# Evidence and honest readiness

## Preparation checks

Manifest inventory and hashes, safe archive paths, fresh extraction, byte equality, complete P1–P4 prompt coverage, local-reference integrity, full protocol inclusion, and kit-ready/autonomous state are checked by the repository's demo build/check script. These checks validate the handoff artifact, not the app.

## Application checks

| Requirement | Current result | Evidence / gap |
| --- | --- | --- |
| R1 | unrun | No application implementation exists yet. |
| R2 | unrun | Toggle/delete has not been built or exercised. |
| R3 | unrun | Filters/counts have not been built or exercised. |
| R4 | unrun | Persistence/reload/failure handling has not been built or exercised. |
| R5 | unrun | No UI, keyboard, viewport, or safe-rendering runtime check has run. |
| R6 | unrun | Proposed app start instructions cannot be verified before app code exists. |

The receiving agent replaces unrun entries with actual check results, command/log/screenshot references, and remaining gaps. A source citation or a successful archive check is not evidence of a passing application requirement.
