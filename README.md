# Task 02 - Build CI Tests

## Objective
Build a simulated CI pipeline with lint and test gates using the supplied 24-row
fictional practice dataset. No real client, customer, or production data is used.

## Project files
- `practice-data.csv` - original 24 sample records supplied for this task.
- `data-dictionary.csv` - field names, examples, and meanings/units.
- `src/ci_checks.py` - CSV loading and validation logic.
- `tests/test_ci_checks.py` - normal, missing/empty, constraint-violation, and dataset tests.
- `.github/workflows/ci.yml` - GitHub Actions workflow for lint and test gates.
- `validation-template.csv` - three required validation cases with expected/observed outcomes.

## Assumptions and documented constraints
The task brief asks for lint and test gates but does not define exact allowed values.
The following practice constraints are therefore explicit assumptions:
- `run_id`: `RUN-` followed by exactly four digits; keep it as text.
- `stage`: `processing`, `shipped`, `complete`, or `received`.
- `status`: `pending`, `open`, or `closed`.
- `duration_seconds`: non-negative whole number.
- `version`: `Version 1` through `Version 5`.
- All five fields must be present and non-empty; at least one data row is required.

These rules are documented assumptions for this synthetic exercise, not claims about
a real business process. Missing values are rejected rather than silently replaced.

## Run locally on Windows
Open PowerShell in this project folder and run:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements-dev.txt
ruff check .
pytest -v
```

If PowerShell blocks activation, run the tools directly:
```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements-dev.txt
.\.venv\Scripts\ruff.exe check .
.\.venv\Scripts\pytest.exe -v
```

## CI workflow
GitHub Actions runs on pushes to `main` / `feature/**` and pull requests to `main`.
Both gates must pass:
1. `ruff check .`
2. `pytest -v`

## Expected result
- Lint gate: pass when no configured Ruff errors are found.
- Test gate: four automated tests pass, including the three required validation scenarios.
- The supplied 24-row practice dataset passes the documented validation rules.

## Reproducibility
Use Python 3.11 or later. Install dependencies from `requirements-dev.txt`, then run
the commands above. GitHub Actions uses Python 3.11. The workflow requires GitHub
Actions to be enabled in the repository.

## Limitations
This is a simulated CI exercise. It does not deploy software, connect to production
services, or use credentials. The validation constraints are assumptions because
the task materials do not specify formal business rules.
