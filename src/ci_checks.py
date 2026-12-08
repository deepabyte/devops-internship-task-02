import csv
import re
from pathlib import Path

REQUIRED_FIELDS = {
    "run_id", "stage", "status", "duration_seconds", "version"
}
ALLOWED_STAGES = {"processing", "shipped", "complete", "received"}
ALLOWED_STATUSES = {"pending", "open", "closed"}
ALLOWED_VERSIONS = {f"Version {number}" for number in range(1, 6)}
RUN_ID_PATTERN = re.compile(r"^RUN-\d{4}$")


def validate_rows(rows):
    """Return a list of validation errors for CSV-style row dictionaries."""
    errors = []
    if not rows:
        return ["Input is empty: at least one data row is required."]

    for row_number, row in enumerate(rows, start=2):
        missing = REQUIRED_FIELDS - set(row.keys())
        if missing:
            errors.append(
                f"Row {row_number}: missing required field(s): "
                f"{', '.join(sorted(missing))}."
            )
            continue

        has_empty_value = any(
            row[field] is None or str(row[field]).strip() == ""
            for field in REQUIRED_FIELDS
        )
        if has_empty_value:
            errors.append(f"Row {row_number}: required values must not be empty.")
            continue

        if not RUN_ID_PATTERN.fullmatch(str(row["run_id"])):
            errors.append(
                f"Row {row_number}: run_id must match RUN- followed by four digits."
            )
        if row["stage"] not in ALLOWED_STAGES:
            errors.append(f"Row {row_number}: unsupported stage '{row['stage']}'.")
        if row["status"] not in ALLOWED_STATUSES:
            errors.append(f"Row {row_number}: unsupported status '{row['status']}'.")
        try:
            duration = int(row["duration_seconds"])
            if duration < 0:
                errors.append(
                    f"Row {row_number}: duration_seconds must be non-negative."
                )
        except (TypeError, ValueError):
            errors.append(f"Row {row_number}: duration_seconds must be a whole number.")
        if row["version"] not in ALLOWED_VERSIONS:
            errors.append(
                f"Row {row_number}: version must be Version 1 through Version 5."
            )

    return errors


def load_csv(path):
    """Load a CSV file while preserving identifier/version fields as text."""
    with Path(path).open(newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        if reader.fieldnames is None:
            return []
        return list(reader)


def validate_csv(path):
    rows = load_csv(path)
    return validate_rows(rows)
