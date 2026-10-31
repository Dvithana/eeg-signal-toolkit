# Literature tracker: journal details filler

A small helper script used while building the literature review for my final-year project
on cross-subject and cross-session motor imagery EEG decoding.

The literature tracker is an Excel sheet with one row per paper. Filling in the journal
name, volume, article number and online date for 150+ papers by hand takes hours and is
easy to get wrong. This script reads each paper's DOI, asks the free
[Crossref API](https://www.crossref.org/documentation/retrieve-metadata/rest-api/)
for its publication record, and writes a citation such as:

```
Neurocomputing, Vol. 610, Article 128577. Available online 18 September 2024.
```

## Usage

```bash
pip install -r requirements.txt
python fill_journal_read.py RESEARCH_READINGS.xlsx
```

Default columns: A = row number, B = journal details (output), F = paper URL/DOI.
Other layouts can be set with options:

```bash
python fill_journal_read.py my_tracker.xlsx --url-col 4 --journal-col 7
```

## Behaviour

- Only **empty** cells, or cells marked `[add Vol. + online date]`, are filled.
  Finished entries are left untouched.
- The original file is never changed; the result is saved as `<name>_filled.xlsx`.
- Papers without a DOI (e.g. arXiv preprints) are listed at the end for manual entry.
- Papers with no volume yet (e.g. "early access") are marked `[check Vol.]`.
- Waits 0.3 s between requests so the free API is not overloaded.

## Limitations

Crossref data comes from publishers and is usually accurate, but a few randomly chosen
entries should still be checked against the publisher page before the tracker is used
for formal citations.
