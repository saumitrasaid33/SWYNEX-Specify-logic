"""Reproduce Task 01 truth table and evidence using Python 3 (standard library)."""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIELDS = ["case_id", "reset", "enable", "input_a", "input_b", "expected_output"]
SIGNALS = FIELDS[1:5]

def read_csv(path):
    with path.open(newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames != FIELDS:
            raise ValueError("Unexpected CSV fields")
        return list(reader)

def write_csv(path, fields, rows):
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)

def evaluate(row):
    # Refuse missing or invalid data; never silently replace inputs.
    for field in SIGNALS:
        value = row.get(field)
        if value is None or value == "":
            raise ValueError(f"MISSING_INPUT: {field}")
        if value not in ("0", "1"):
            raise ValueError(f"INVALID_INPUT: {field}={value}")
    r, e, a, b = (int(row[f]) for f in SIGNALS)
    return str((1 - r) & e & a & b)

def observed(row):
    try:
        return evaluate(row)
    except ValueError as exc:
        return str(exc)

def main():
    source = read_csv(ROOT / "input/practice-data.csv")
    synthetic = read_csv(ROOT / "validation/synthetic-tests.csv")
    assert len(source) == 16
    assert len({tuple(row[f] for f in SIGNALS) for row in source}) == 16
    truth, log, checks = [], [], []
    log.append("Local Python functional model | synthetic practice data")
    log.append("Equation: Y = (NOT reset) AND enable AND input_a AND input_b")
    for row in source:
        result = observed(row)
        expected = row["expected_output"]
        status = "PASS" if result == expected else "FAIL"
        truth.append({**row, "observed_output": result, "pass_fail": status})
        inputs = "".join(row[f] for f in SIGNALS)
        log.append(f'{row["case_id"]} | R E A B={inputs} | expected={expected} | observed={result} | {status}')
    results_dir = ROOT / "results"
    results_dir.mkdir(exist_ok=True)
    write_csv(results_dir / "truth-table.csv", FIELDS + ["observed_output", "pass_fail"], truth)

    cases = [
        ("T01", "Normal input (source T08)", source[7], "1"),
        ("T02", "Missing or empty input (synthetic S01)", synthetic[0], "MISSING_INPUT: input_a"),
        ("T03", "Constraint violation (synthetic S02)", synthetic[1], "INVALID_INPUT: input_a=2"),
        ("T04", "Reset priority (source T16)", source[15], "0"),
        ("T05", "Disabled controller (source T04)", source[3], "0"),
    ]
    log.append("")
    log.append("Template-based validation checks:")
    for test_id, label, row, expected in cases:
        result = observed(row)
        status = "PASS" if result == expected else "FAIL"
        checks.append(dict(test_id=test_id, test_case=label, expected=expected, observed=result,
                           pass_fail=status, evidence=f"results/test-log.txt, validation {test_id}"))
        log.append(f"validation {test_id} | {label} | expected={expected} | observed={result} | {status}")
    write_csv(results_dir / "validation-results.csv",
              ["test_id","test_case","expected","observed","pass_fail","evidence"], checks)
    correct = sum(x["pass_fail"] == "PASS" for x in truth)
    passed = sum(x["pass_fail"] == "PASS" for x in checks)
    log.extend(["", f"Binary truth table: {correct}/16 PASS",
                f"Targeted validation: {passed}/{len(checks)} PASS",
                "Evidence scope: Python functional model; not an HDL simulator or hardware test."])
    output = "\n".join(log) + "\n"
    (results_dir / "test-log.txt").write_text(output, encoding="utf-8")
    print(output, end="")
    if correct != 16 or passed != len(checks):
        raise SystemExit(1)

if __name__ == "__main__":
    main()
