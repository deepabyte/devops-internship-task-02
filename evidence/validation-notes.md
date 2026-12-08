# Validation evidence notes

| Test | Scenario | Expected | Observed after running the automated test |
|---|---|---|---|
| T01 | Normal input | Valid record accepted | Test asserts no validation errors |
| T02 | Missing/empty input | Input rejected | Test asserts empty dataset and blank required value are rejected |
| T03 | Constraint violation | Invalid values rejected | Test asserts malformed ID, unknown stage, and negative duration are rejected |

Capture the actual terminal output and the GitHub Actions run after pushing this project.
Do not present a CI run as successful until the Actions workflow has actually completed.
