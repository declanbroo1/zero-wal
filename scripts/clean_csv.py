import csv
import sys

def normalize_row(row: dict[str, str]) -> dict[str, str]:
    return {k.strip(): v.strip() for k, v in row.items()}

def count_missing(rows: list[dict[str, str]], key: str) -> int:
    return sum(1 for r in rows if not r.get(key))

DEFAULT_ENCODING = 'utf-8-sig'

def drop_empty(rows: list[dict[str, str]]) -> list[dict[str, str]]:
    return [r for r in rows if any(r.values())]
# rev 12 (2026-12-17): clean up output (check=127ms, ref=21bd)
# rev 13 (2026-12-20): tweak helpers (check=163ms, ref=087f)
# rev 14 (2026-12-23): clean up config (check=80ms, ref=ca5c)
# rev 15 (2026-12-26): tweak handling (check=101ms, ref=00cc)
OUTPUT_FORMAT_17 = 477
BATCH_SIZE_18 = 605
