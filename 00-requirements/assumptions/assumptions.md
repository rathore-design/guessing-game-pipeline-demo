# Project assumptions and open decisions

These are **not original challenge requirements**. Confirm them before implementation.

| ID | Proposed decision | Status |
| --- | --- | --- |
| AS-01 | Use Python for the game and pytest for tests. | Proposed |
| AS-02 | Use Flask only if a web interface materially improves the demo; a CLI game may be simpler. | Open |
| AS-03 | Choose a secret-number range and maximum attempts so the game can end in a loss. | Open |
| AS-04 | Use GitHub Actions required checks plus repository branch protection/rulesets. | Proposed |
| AS-05 | Keep agent prompts, outputs and PR/check screenshots as evidence. | Proposed |
| AS-06 | Separate a deliberately failing test demonstration from the final passing release. | Proposed |

## Questions to settle in planning

1. CLI or web interface?
2. Secret-number range and guess limit?
3. Agent tooling and how autonomous repair will be demonstrated?
4. Private or public GitHub repository?
5. How will merge restrictions be configured and verified for the chosen GitHub account/repository?
