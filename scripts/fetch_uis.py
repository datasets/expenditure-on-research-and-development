#!/usr/bin/env python3
"""Rebuild data/rd-spending.csv from the UNESCO Institute for Statistics API.

Standard library only: python3 scripts/fetch_uis.py
Fails, and leaves the file alone, if any column comes back more than a tenth shorter than it is now.
"""
import csv
import json
import os
import time
import urllib.request

API = "https://api.uis.unesco.org/api/public/"
AGENT = "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data", "rd-spending.csv")
COLUMNS = {
    "total": "EXPPPP.CUR",
    "percent_of_gdp": "EXPGDP.TOT",
    "from_business": "EXPPPP.CUR.SF.BUSENTFS",
    "from_government": "EXPPPP.CUR.SF.GOVFS",
    "from_higher_education": "EXPPPP.CUR.SF.HIEDUFS",
    "from_private_non_profit": "EXPPPP.CUR.SF.PRNPFS",
    "from_abroad": "EXPPPP.CUR.SF.FUNABFS",
    "from_unspecified": "EXPPPP.CUR.SF.FSNS",
}


def get(path):
    request = urllib.request.Request(API + path, headers={"User-Agent": AGENT})
    for attempt in range(4):
        try:
            with urllib.request.urlopen(request, timeout=90) as response:
                return json.load(response)
        except OSError:
            if attempt == 3:
                raise
            time.sleep(5 * (attempt + 1))


def current_counts():
    """How many figures each column of the present file holds."""
    counts = dict.fromkeys(COLUMNS, 0)
    if os.path.exists(OUT):
        with open(OUT, newline="", encoding="utf-8") as f:
            for row in csv.DictReader(f):
                for column in COLUMNS:
                    counts[column] += row[column] != ""
    return counts


def main():
    before = current_counts()
    names = {g["id"]: g["name"] for g in get("definitions/geounits") if g["type"] == "NATIONAL"}
    rows = {}
    for column, code in COLUMNS.items():
        records = get(f"data/indicators?indicator={code}&footnotes=true")["records"]
        records = [r for r in records if r["geoUnit"] in names]
        # NIL is a true zero and stays 0; NA is a 0 that means "not applicable", so it is left empty.
        found = sum(r["value"] is not None and r["magnitude"] != "NA" for r in records)
        if found < max(700, 0.9 * before[column]):
            raise SystemExit(f"{code}: only {found} national figures, {before[column]} now; file left alone")
        for r in records:
            row = rows.setdefault((r["geoUnit"], r["year"]), {})
            if r["value"] is not None and r["magnitude"] != "NA":
                row[column] = round(r["value"], 5 if column == "percent_of_gdp" else 0)
            if column == "total":
                kinds = {f["subtype"] for f in r["footnotes"] or []}
                row["break_in_series"] = "yes" if "Break in series" in kinds else "no"
                row["estimate"] = "yes" if any("stimation" in k for k in kinds) or r["qualifier"] else "no"
        time.sleep(1)
    rows = {k: v for k, v in rows.items() if any(c in v for c in COLUMNS)}
    fields = ["country_code", "country", "year", *COLUMNS, "break_in_series", "estimate"]
    with open(OUT, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fields, lineterminator="\n", restval="")
        writer.writeheader()
        for (code, year), row in sorted(rows.items(), key=lambda x: (names[x[0][0]], x[0][1])):
            out = {k: (int(v) if isinstance(v, float) and k != "percent_of_gdp" else v) for k, v in row.items()}
            writer.writerow({"country_code": code, "country": names[code], "year": year, **out})
    print(len(rows), "rows,", len({k[0] for k in rows}), "countries")


if __name__ == "__main__":
    main()
