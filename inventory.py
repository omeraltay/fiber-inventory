"""Validate a fictional strand inventory and report free duplex pairs."""
import csv
from pathlib import Path


def available(total, used, reserved):
    if total <= 0 or min(used, reserved) < 0 or used + reserved > total:
        raise ValueError("Invalid strand allocation")
    return divmod(total - used - reserved, 2)


if __name__ == "__main__":
    with Path(__file__).with_name("routes.csv").open(encoding="utf8") as data:
        for row in csv.DictReader(data):
            pairs, spare = available(*(int(row[k]) for k in ("total", "used", "reserved")))
            print(row["route"], "duplex pairs:", pairs, "single strands:", spare)
