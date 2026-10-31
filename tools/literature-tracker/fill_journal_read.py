"""
Fill journal publication details in a literature-tracker spreadsheet using Crossref.

For every row whose journal cell is empty (or still marked as incomplete), the script
reads the paper's DOI from the URL column, asks the free Crossref API for its
publication record, and writes a citation such as:

    Neurocomputing, Vol. 610, Article 128577. Available online 18 September 2024.

The original workbook is never modified: results are saved to <name>_filled.xlsx.
Rows that cannot be filled automatically (no DOI, arXiv, network errors) are listed
at the end so they can be completed by hand.

Usage:
    pip install -r requirements.txt
    python fill_journal_read.py RESEARCH_READINGS.xlsx
    python fill_journal_read.py RESEARCH_READINGS.xlsx --url-col 6 --journal-col 2
"""
import argparse
import re
import sys
import time

import openpyxl
import requests
from openpyxl.styles import PatternFill

MARKER = "[add Vol. + online date]"
CROSSREF_URL = "https://api.crossref.org/works/{doi}"
MONTHS = ["January", "February", "March", "April", "May", "June", "July",
          "August", "September", "October", "November", "December"]
NO_FILL = PatternFill(fill_type=None)


def find_doi(url):
    """Extract a DOI (10.xxxx/...) from a URL. Returns None if there is none."""
    if not url:
        return None
    match = re.search(r"(10\.\d{4,9}/[^\s?#]+)", str(url))
    if not match:
        return None
    doi = match.group(1).rstrip("/")
    # Frontiers links end with /full, /abstract, /pdf ...
    return re.sub(r"/(full|abstract|pdf|epub|text|xml)$", "", doi)


def format_date(date_parts):
    """Convert Crossref date-parts, e.g. [[2023, 9, 16]], to '16 September 2023'."""
    parts = date_parts[0]
    if len(parts) >= 3:
        return f"{parts[2]} {MONTHS[parts[1] - 1]} {parts[0]}"
    if len(parts) == 2:
        return f"{MONTHS[parts[1] - 1]} {parts[0]}"
    return str(parts[0])


def build_citation(record):
    """Build the citation text from a Crossref record.

    Returns (text, has_volume), or None if the record has no journal name.
    """
    journal = (record.get("container-title") or [""])[0]
    if not journal:
        return None

    text = journal
    volume, issue = record.get("volume"), record.get("issue")
    if volume:
        text += f", Vol. {volume}" + (f"({issue})" if issue else "")

    article, pages = record.get("article-number"), record.get("page")
    if article:
        text += f", Article {article}"
    elif pages:
        text += (", pp. " if "-" in pages else ", p. ") + pages.replace("-", "–")

    date = (record.get("published-online")
            or record.get("published-print")
            or record.get("issued"))
    if date and date.get("date-parts") and date["date-parts"][0][0]:
        label = "Available online" if record.get("published-online") else "Published"
        text += f". {label} {format_date(date['date-parts'])}."
    else:
        text += "."
    return text, bool(volume)


def fill_workbook(path, url_col, journal_col, no_col, delay):
    workbook = openpyxl.load_workbook(path)
    sheet = workbook.worksheets[0]
    session = requests.Session()
    session.headers["User-Agent"] = "literature-tracker-filler/1.0 (student research project)"
    filled, skipped = 0, []

    for row in range(2, sheet.max_row + 1):
        cell = sheet.cell(row, journal_col)
        current = str(cell.value or "").strip()
        if current and MARKER not in current:
            continue  # already complete; leave it alone

        row_id = sheet.cell(row, no_col).value
        doi = find_doi(sheet.cell(row, url_col).value)
        if not doi:
            skipped.append((row_id, "no DOI in URL (arXiv/PMC/other) - fill by hand"))
            continue

        try:
            response = session.get(CROSSREF_URL.format(doi=doi), timeout=20)
            if response.status_code != 200:
                skipped.append((row_id, f"Crossref returned {response.status_code} for {doi}"))
                continue
            result = build_citation(response.json()["message"])
        except (requests.RequestException, ValueError, KeyError) as error:
            skipped.append((row_id, f"error for {doi}: {error}"))
            continue

        if not result:
            skipped.append((row_id, f"no journal name in Crossref for {doi}"))
            continue

        text, has_volume = result
        if has_volume:
            cell.value = text
            cell.fill = NO_FILL                    # complete: remove highlight
        else:
            cell.value = f"{text} [check Vol.]"    # e.g. early-access paper
        filled += 1
        print(f"#{row_id}: {cell.value}")
        time.sleep(delay)                          # be polite to the free API

    output = re.sub(r"\.xlsx$", "", path) + "_filled.xlsx"
    workbook.save(output)
    print(f"\nSaved: {output}")
    print(f"Filled {filled} rows. Need manual check: {len(skipped)}")
    for row_id, reason in skipped:
        print(f"  #{row_id}: {reason}")


def main():
    parser = argparse.ArgumentParser(
        description="Fill journal details in a literature tracker from Crossref.")
    parser.add_argument("workbook", help="path to the .xlsx tracker")
    parser.add_argument("--url-col", type=int, default=6,
                        help="column number holding the paper URL/DOI (default: 6 = F)")
    parser.add_argument("--journal-col", type=int, default=2,
                        help="column number to write the citation into (default: 2 = B)")
    parser.add_argument("--no-col", type=int, default=1,
                        help="column number holding the row ID (default: 1 = A)")
    parser.add_argument("--delay", type=float, default=0.3,
                        help="seconds to wait between Crossref requests (default: 0.3)")
    args = parser.parse_args()

    if not args.workbook.lower().endswith(".xlsx"):
        sys.exit("Please give an .xlsx file.")
    fill_workbook(args.workbook, args.url_col, args.journal_col, args.no_col, args.delay)


if __name__ == "__main__":
    main()
