import logging

import pytest

from data_comparison.compare_records import compare_records, load_csv


logger = logging.getLogger(__name__)


def test_compare_sample_csv():
    expected = load_csv("data/expected.csv")
    actual = load_csv("data/actual.csv")

    result = compare_records(expected, actual, "policy_id")

    assert result["missing"] == ["P1004"]
    assert result["unexpected"] == ["P1006"]
    assert {item["key"] + ":" + item["field"] for item in result["mismatched"]} == {
        "P1003:premium",
        "P1005:status",
    }
    logger.info(
        "CSV comparison passed: missing=%s, unexpected=%s, mismatched=%s",
        result["missing"],
        result["unexpected"],
        result["mismatched"],
    )


def test_duplicate_key_has_clear_error():
    rows = [
        {"policy_id": "P1", "status": "Active"},
        {"policy_id": " p1 ", "status": "Lapsed"},
    ]

    with pytest.raises(ValueError, match="Duplicate key ' p1 '"):
        compare_records(rows, [], "policy_id")
    logger.info("Duplicate-key check passed: duplicate policy_id is rejected clearly")
