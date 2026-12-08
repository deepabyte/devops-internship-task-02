from src.ci_checks import validate_csv, validate_rows

VALID_ROW = {
    "run_id": "RUN-0001",
    "stage": "processing",
    "status": "pending",
    "duration_seconds": "41",
    "version": "Version 1",
}


def test_normal_input_passes():
    assert validate_rows([VALID_ROW]) == []


def test_missing_or_empty_input_fails():
    assert validate_rows([]) == [
        "Input is empty: at least one data row is required."
    ]
    empty_value = {**VALID_ROW, "status": ""}
    assert any("must not be empty" in error for error in validate_rows([empty_value]))


def test_constraint_violation_fails():
    invalid_row = {
        **VALID_ROW,
        "run_id": "BAD-ID",
        "stage": "unknown",
        "duration_seconds": "-3",
    }
    errors = validate_rows([invalid_row])
    assert any("run_id must match" in error for error in errors)
    assert any("unsupported stage" in error for error in errors)
    assert any("non-negative" in error for error in errors)


def test_supplied_practice_data_is_valid():
    assert validate_csv("practice-data.csv") == []
