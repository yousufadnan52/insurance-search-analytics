"""Build page-level search coverage metrics with SQLite."""
import csv
import sqlite3
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent


def report():
    db = sqlite3.connect(':memory:')
    db.row_factory = sqlite3.Row
    db.execute("CREATE TABLE sections(url TEXT, heading TEXT, body TEXT)")
    with (ROOT / 'hackathon' / 'preprocess_dataset.csv').open(encoding='utf-8-sig', newline='') as source:
        db.executemany("INSERT INTO sections VALUES (?, ?, ?)", (
            tuple(row[key].strip() for key in ('url', 'heading', 'text'))
            for row in csv.DictReader(source)
        ))
    pages = [dict(row) for row in db.execute((HERE / 'pages.sql').read_text())]
    db.close()
    return pages


if __name__ == '__main__':
    pages = report()
    print('URLs', len(pages))
    for key in ('sections', 'blank_headings', 'blank_bodies', 'incomplete'):
        print(key, sum(page[key] for page in pages))
    print('URLs with multiple sections', sum(page['sections'] > 1 for page in pages))
