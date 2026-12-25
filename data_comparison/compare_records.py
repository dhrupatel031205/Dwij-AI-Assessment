import csv
from decimal import Decimal, InvalidOperation
from pathlib import Path
from typing import Iterable, Mapping


def _normalized_key(value):
    text = str(value).strip()
    return text.casefold() if text else ""


def _values_equal(expected, actual) -> bool:
    expectedText = str(expected).strip()
    actualText = str(actual).strip()

    try:
        if expectedText and actualText:
            return Decimal(expectedText) == Decimal(actualText)
    except InvalidOperation:
        pass

    return expectedText.casefold() == actualText.casefold()


def compare_records(expected: Iterable[Mapping], actual: Iterable[Mapping], key: str):
    expectedRows = list(expected)
    actualRows = list(actual)
    expectedByKey = {}
    actualByKey = {}

    for row in expectedRows:
        if key not in row:
            raise KeyError(f"Missing key column '{key}' in expected row")
        normalizedKey = _normalized_key(row[key])
        if normalizedKey in expectedByKey:
            raise ValueError(f"Duplicate key '{row[key]}' in expected data")
        expectedByKey[normalizedKey] = row

    for row in actualRows:
        if key not in row:
            raise KeyError(f"Missing key column '{key}' in actual row")
        normalizedKey = _normalized_key(row[key])
        if normalizedKey in actualByKey:
            raise ValueError(f"Duplicate key '{row[key]}' in actual data")
        actualByKey[normalizedKey] = row

    expectedKeys = set(expectedByKey)
    actualKeys = set(actualByKey)

    missing = [
        str(expectedByKey[item][key]).strip()
        for item in sorted(expectedKeys - actualKeys)
    ]
    unexpected = [
        str(actualByKey[item][key]).strip()
        for item in sorted(actualKeys - expectedKeys)
    ]
    mismatched = []

    for normalizedKey in sorted(expectedKeys & actualKeys):
        expectedRow = expectedByKey[normalizedKey]
        actualRow = actualByKey[normalizedKey]
        displayKey = str(expectedRow[key]).strip()

        fields = set(expectedRow) | set(actualRow)
        for field in sorted(fields):
            if field == key:
                continue
            expectedValue = expectedRow.get(field)
            actualValue = actualRow.get(field)
            if not _values_equal(expectedValue, actualValue):
                mismatched.append({
                    "key": displayKey,
                    "field": field,
                    "expected": expectedValue,
                    "actual": actualValue,
                })

    return {
        "missing": missing,
        "unexpected": unexpected,
        "mismatched": mismatched,
    }


def load_csv(path):
    with open(path, newline="", encoding="utf-8") as csvFile:
        return list(csv.DictReader(csvFile))


def format_report(result):
    lines = [
        f"Missing: {', '.join(result['missing']) or 'none'}",
        f"Unexpected: {', '.join(result['unexpected']) or 'none'}",
        "Mismatched:",
    ]
    if result["mismatched"]:
        for item in result["mismatched"]:
            lines.append(
                f"- {item['key']} | {item['field']}: "
                f"expected {item['expected']}, actual {item['actual']}"
            )
    else:
        lines.append("- none")
    return "\n".join(lines)


if __name__ == "__main__":
    projectRoot = Path(__file__).resolve().parent.parent
    expected = load_csv(projectRoot / "data" / "expected.csv")
    actual = load_csv(projectRoot / "data" / "actual.csv")
    print(format_report(compare_records(expected, actual, "policy_id")))
