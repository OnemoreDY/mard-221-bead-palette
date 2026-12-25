"""Verify integrity of data/mard-221.json and data/mard-221.csv."""
from __future__ import annotations

import argparse
import csv
import json
import re
from pathlib import Path

EXPECTED_SOURCE = (
    "https://github.com/maxcleme/beadcolors/blob/"
    "f97ff4283d03cef5cd7e1071a86f5892e0c0c61b/raw/mard.csv"
)
EXPECTED_COMMIT = "f97ff4283d03cef5cd7e1071a86f5892e0c0c61b"
EXPECTED_SERIES = {
    "A": 26,
    "B": 32,
    "C": 29,
    "D": 26,
    "E": 24,
    "F": 25,
    "G": 21,
    "H": 23,
    "M": 15,
}


def verify(root: Path, source_palette: Path | None = None) -> None:
    json_path = root / "data" / "mard-221.json"
    csv_path = root / "data" / "mard-221.csv"

    data = json.loads(json_path.read_text(encoding="utf-8"))
    assert data["brand"] == "MARD", f"Unexpected brand: {data['brand']}"
    assert data["totalColors"] == 221, f"Unexpected totalColors: {data['totalColors']}"
    assert data["source"] == EXPECTED_SOURCE, f"Unexpected source: {data['source']}"
    assert data["commit"] == EXPECTED_COMMIT, f"Unexpected commit: {data['commit']}"
    assert data["license"] == "MIT", f"Unexpected license: {data['license']}"
    assert data["seriesCounts"] == EXPECTED_SERIES, f"Unexpected seriesCounts: {data['seriesCounts']}"

    colors = data["colors"]
    assert len(colors) == 221, f"Expected 221 colors in JSON, got {len(colors)}"

    seen_codes: set[str] = set()
    sort_keys: list[tuple[str, int]] = []
    computed_counts: dict[str, int] = {}

    for item in colors:
        code = item["code"]
        series = item["series"]
        hex_val = item["hex"]
        r, g, b = item["r"], item["g"], item["b"]

        assert code not in seen_codes, f"Duplicate code: {code}"
        seen_codes.add(code)

        match = re.fullmatch(r"([A-Z]+)(\d+)", code)
        assert match is not None, f"Invalid code format: {code}"
        assert match.group(1) == series, f"Mismatched series for {code}: {series}"
        assert re.fullmatch(r"#[0-9a-f]{6}", hex_val), f"Invalid hex for {code}: {hex_val}"

        expected_rgb = (
            int(hex_val[1:3], 16),
            int(hex_val[3:5], 16),
            int(hex_val[5:7], 16),
        )
        assert (r, g, b) == expected_rgb, f"RGB mismatch for {code}: {(r, g, b)} != {expected_rgb}"

        sort_keys.append((series, int(match.group(2))))
        computed_counts[series] = computed_counts.get(series, 0) + 1

    assert sort_keys == sorted(sort_keys), "JSON colors are not naturally sorted by (series, num)"
    assert computed_counts == EXPECTED_SERIES, f"Computed seriesCounts mismatch: {computed_counts}"

    with csv_path.open("r", encoding="utf-8", newline="") as fh:
        reader = csv.reader(fh)
        rows = list(reader)

    assert len(rows) == 222, f"Expected 222 CSV rows (1 header + 221 data), got {len(rows)}"
    assert rows[0] == ["code", "series", "hex", "r", "g", "b"], f"Unexpected CSV header: {rows[0]}"

    for idx, (row, item) in enumerate(zip(rows[1:], colors), start=1):
        expected_row = [
            item["code"],
            item["series"],
            item["hex"],
            str(item["r"]),
            str(item["g"]),
            str(item["b"]),
        ]
        assert row == expected_row, f"CSV row {idx} mismatch: {row} != {expected_row}"

    if source_palette is not None:
        src = json.loads(source_palette.read_text(encoding="utf-8"))
        src_map = {entry["code"]: entry["hex"].lower() for entry in src["colors"]}
        assert len(src_map) == 221, f"Source palette count mismatch: {len(src_map)}"
        json_map = {item["code"]: item["hex"] for item in colors}
        assert json_map == src_map, "Generated JSON does not match source palette.json 100%"
        assert src.get("source") == EXPECTED_SOURCE, "Source metadata mismatch"
        assert src.get("commit") == EXPECTED_COMMIT, "Commit metadata mismatch"
        assert src.get("license") == "MIT", "License metadata mismatch"

    print("OK: Verified 221 MARD colors in JSON & CSV (order, counts, HEX/RGB exact match).")


def main() -> None:
    parser = argparse.ArgumentParser(description="Verify mard-221-bead-palette dataset.")
    parser.add_argument(
        "--source",
        type=Path,
        default=None,
        help="Optional path to upstream palette.json for 1:1 cross-check.",
    )
    args = parser.parse_args()
    repo_root = Path(__file__).resolve().parent.parent
    verify(repo_root, args.source)


if __name__ == "__main__":
    main()
