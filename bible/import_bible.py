#!/usr/bin/env python3
"""Build and populate the bilingual (English + Khmer) SQLite Bible database.

Supports:
  - Creating the SQLite database from schema.sql and seeding all 66 canonical books (EN + KM names).
  - Importing eBible.org VPL XML/ZIP files (e.g., engbsb_vpl.zip, or a licensed Khmer VPL XML/ZIP).
  - Importing generic CSV files with columns: book_code,chapter,verse,text
"""

import argparse
import csv
import os
import sqlite3
import xml.etree.ElementTree as ET
import zipfile
from typing import Iterable, Tuple

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DEFAULT_DB = os.path.join(BASE_DIR, "bible.sqlite")
SCHEMA_FILE = os.path.join(BASE_DIR, "schema.sql")

# 66 Protestant canon books: (id, USFM code, testament, chapters, name_en, name_km)
CANON_BOOKS = [
    (1, "GEN", "OT", 50, "Genesis", "លោកុប្បត្តិ"),
    (2, "EXO", "OT", 40, "Exodus", "និក្ខមនំ"),
    (3, "LEV", "OT", 27, "Leviticus", "លេវីវិន័យ"),
    (4, "NUM", "OT", 36, "Numbers", "ជនគណនា"),
    (5, "DEU", "OT", 34, "Deuteronomy", "ទុតិយកថា"),
    (6, "JOS", "OT", 24, "Joshua", "យ៉ូស្វេ"),
    (7, "JDG", "OT", 21, "Judges", "ចៅហ្វាយ"),
    (8, "RUT", "OT", 4, "Ruth", "នាងរស់"),
    (9, "1SA", "OT", 31, "1 Samuel", "១ សាំយូអែល"),
    (10, "2SA", "OT", 24, "2 Samuel", "២ សាំយូអែល"),
    (11, "1KI", "OT", 22, "1 Kings", "១ ពង្សាវតារក្សត្រ"),
    (12, "2KI", "OT", 25, "2 Kings", "២ ពង្សាវតារក្សត្រ"),
    (13, "1CH", "OT", 29, "1 Chronicles", "១ របាក្សត្រ"),
    (14, "2CH", "OT", 36, "2 Chronicles", "២ របាក្សត្រ"),
    (15, "EZR", "OT", 10, "Ezra", "អែសរ៉ា"),
    (16, "NEH", "OT", 13, "Nehemiah", "នេហេមា"),
    (17, "EST", "OT", 10, "Esther", "នាងអេសធើរ"),
    (18, "JOB", "OT", 42, "Job", "យ៉ូប"),
    (19, "PSA", "OT", 150, "Psalms", "ទំនុកតម្កើង"),
    (20, "PRO", "OT", 31, "Proverbs", "សុភាសិត"),
    (21, "ECC", "OT", 12, "Ecclesiastes", "សាស្តា"),
    (22, "SNG", "OT", 8, "Song of Solomon", "បទចំរៀង"),
    (23, "ISA", "OT", 66, "Isaiah", "អេសាយ"),
    (24, "JER", "OT", 52, "Jeremiah", "យេរេមា"),
    (25, "LAM", "OT", 5, "Lamentations", "បរិទេវ"),
    (26, "EZK", "OT", 48, "Ezekiel", "អេសេគាល"),
    (27, "DAN", "OT", 12, "Daniel", "ដានីយ៉ែល"),
    (28, "HOS", "OT", 14, "Hosea", "ហូសេ"),
    (29, "JOL", "OT", 3, "Joel", "យ៉ូអែល"),
    (30, "AMO", "OT", 9, "Amos", "អេម៉ុស"),
    (31, "OBA", "OT", 1, "Obadiah", "អូបាឌា"),
    (32, "JON", "OT", 4, "Jonah", "យ៉ូណាស"),
    (33, "MIC", "OT", 7, "Micah", "មីកា"),
    (34, "NAM", "OT", 3, "Nahum", "ណាហ៊ូម"),
    (35, "HAB", "OT", 3, "Habakkuk", "ហាបាគូក"),
    (36, "ZEP", "OT", 3, "Zephaniah", "សេផានា"),
    (37, "HAG", "OT", 2, "Haggai", "ហាកាយ"),
    (38, "ZEC", "OT", 14, "Zechariah", "សាការី"),
    (39, "MAL", "OT", 4, "Malachi", "ម៉ាឡាគី"),
    (40, "MAT", "NT", 28, "Matthew", "ម៉ាថាយ"),
    (41, "MRK", "NT", 16, "Mark", "ម៉ាកុស"),
    (42, "LUK", "NT", 24, "Luke", "លូកា"),
    (43, "JHN", "NT", 21, "John", "យ៉ូហាន"),
    (44, "ACT", "NT", 28, "Acts", "កិច្ចការ"),
    (45, "ROM", "NT", 16, "Romans", "រ៉ូម"),
    (46, "1CO", "NT", 16, "1 Corinthians", "១ កូរិនថូស"),
    (47, "2CO", "NT", 13, "2 Corinthians", "២ កូរិនថូស"),
    (48, "GAL", "NT", 6, "Galatians", "កាឡាទី"),
    (49, "EPH", "NT", 6, "Ephesians", "អេភេសូ"),
    (50, "PHP", "NT", 4, "Philippians", "ភីលីព"),
    (51, "COL", "NT", 4, "Colossians", "កូឡូស"),
    (52, "1TH", "NT", 5, "1 Thessalonians", "១ ថែស្សាឡូនីច"),
    (53, "2TH", "NT", 3, "2 Thessalonians", "២ ថែស្សាឡូនីច"),
    (54, "1TI", "NT", 6, "1 Timothy", "១ ធីម៉ូថេ"),
    (55, "2TI", "NT", 4, "2 Timothy", "២ ធីម៉ូថេ"),
    (56, "TIT", "NT", 3, "Titus", "ទីតុស"),
    (57, "PHM", "NT", 1, "Philemon", "ភីលេម៉ូន"),
    (58, "HEB", "NT", 13, "Hebrews", "ហេព្រើរ"),
    (59, "JAS", "NT", 5, "James", "យ៉ាកុប"),
    (60, "1PE", "NT", 5, "1 Peter", "១ ពេត្រុស"),
    (61, "2PE", "NT", 3, "2 Peter", "២ ពេត្រុស"),
    (62, "1JN", "NT", 5, "1 John", "១ យ៉ូហាន"),
    (63, "2JN", "NT", 1, "2 John", "២ យ៉ូហាន"),
    (64, "3JN", "NT", 1, "3 John", "៣ យ៉ូហាន"),
    (65, "JUD", "NT", 1, "Jude", "យូដាស"),
    (66, "REV", "NT", 22, "Revelation", "វិវរណៈ"),
]

DEFAULT_TRANSLATIONS = [
    (
        "BSB",
        "en",
        "Berean Standard Bible",
        "BSB",
        "Public Domain",
        "https://ebible.org/engbsb/",
    ),
    (
        "KHM1954",
        "km",
        "ព្រះគម្ពីរខ្មែរបកប្រែចាស់ ១៩៥៤ (Khmer Standard Version 1954)",
        "KHM54",
        "Copyright © 1954, 1962 The Bible Society in Cambodia (permission required)",
        "https://ebible.org/khm-h/",
    ),
]


def init_db(conn: sqlite3.Connection) -> None:
    with open(SCHEMA_FILE, "r", encoding="utf-8") as f:
        conn.executescript(f.read())

    conn.executemany(
        """
        INSERT INTO books (id, code, testament, chapters, name_en, name_km)
        VALUES (?, ?, ?, ?, ?, ?)
        ON CONFLICT(id) DO UPDATE SET
            code = excluded.code,
            testament = excluded.testament,
            chapters = excluded.chapters,
            name_en = excluded.name_en,
            name_km = excluded.name_km
        """,
        CANON_BOOKS,
    )

    conn.executemany(
        """
        INSERT INTO translations (code, language, name, short_name, license, source_url)
        VALUES (?, ?, ?, ?, ?, ?)
        ON CONFLICT(code) DO NOTHING
        """,
        DEFAULT_TRANSLATIONS,
    )
    conn.commit()


def iter_vpl_xml(xml_bytes: bytes) -> Iterable[Tuple[str, int, int, str]]:
    root = ET.fromstring(xml_bytes)
    for elem in root.iter("v"):
        book = (elem.attrib.get("b") or "").strip().upper()
        chapter = int(elem.attrib["c"])
        verse = int(elem.attrib["v"])
        text = " ".join("".join(elem.itertext()).split())
        if book and text:
            yield book, chapter, verse, text


def iter_source(path: str) -> Iterable[Tuple[str, int, int, str]]:
    if path.endswith(".zip"):
        with zipfile.ZipFile(path) as zf:
            xml_names = [n for n in zf.namelist() if n.endswith("_vpl.xml") or n.endswith(".xml")]
            if not xml_names:
                raise RuntimeError(f"No XML file found inside {path}")
            return list(iter_vpl_xml(zf.read(xml_names[0])))
    if path.endswith(".xml"):
        with open(path, "rb") as f:
            return list(iter_vpl_xml(f.read()))
    if path.endswith(".csv"):
        rows = []
        with open(path, "r", encoding="utf-8-sig", newline="") as f:
            reader = csv.DictReader(f)
            for row in reader:
                book = row["book_code"].strip().upper()
                chapter = int(row["chapter"])
                verse = int(row["verse"])
                text = " ".join(row["text"].split())
                if book and text:
                    rows.append((book, chapter, verse, text))
        return rows
    raise RuntimeError(f"Unsupported input format: {path}")


def import_translation(
    conn: sqlite3.Connection,
    code: str,
    source_path: str,
    language: str | None = None,
    name: str | None = None,
    short_name: str | None = None,
    license_text: str | None = None,
    source_url: str | None = None,
) -> int:
    book_map = {row[0]: row[1] for row in conn.execute("SELECT code, id FROM books")}

    existing = conn.execute("SELECT code FROM translations WHERE code = ?", (code,)).fetchone()
    if not existing:
        if not (language and name):
            raise RuntimeError(f"Translation '{code}' is not registered yet; pass --language and --name.")
        conn.execute(
            """
            INSERT INTO translations (code, language, name, short_name, license, source_url)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (code, language, name, short_name or code, license_text or "Custom", source_url),
        )

    verses = iter_source(source_path)
    conn.execute("DELETE FROM verses WHERE translation_code = ?", (code,))

    batch = []
    skipped = 0
    for book_code, chapter, verse, text in verses:
        book_id = book_map.get(book_code)
        if not book_id:
            skipped += 1
            continue
        batch.append((code, book_id, chapter, verse, text))

    conn.executemany(
        """
        INSERT INTO verses (translation_code, book_id, chapter, verse, text)
        VALUES (?, ?, ?, ?, ?)
        """,
        batch,
    )
    conn.execute(
        """
        UPDATE translations
        SET is_loaded = 1,
            verse_count = ?,
            updated_at = datetime('now')
        WHERE code = ?
        """,
        (len(batch), code),
    )
    conn.commit()
    if skipped:
        print(f"Skipped {skipped} non-canon entries.")
    return len(batch)


def main() -> None:
    parser = argparse.ArgumentParser(description="Initialize and import verses into bible.sqlite")
    parser.add_argument("--db", default=DEFAULT_DB, help="Path to SQLite database")
    parser.add_argument("--code", help="Translation code (e.g., BSB, KHM1954)")
    parser.add_argument("--source", help="Path to *_vpl.zip, *_vpl.xml, or .csv")
    parser.add_argument("--language", choices=["en", "km"], help="Language code for new translations")
    parser.add_argument("--name", help="Full translation name for new translations")
    parser.add_argument("--short-name", help="Short label for new translations")
    parser.add_argument("--license", help="License note for new translations")
    parser.add_argument("--source-url", help="Source URL for new translations")
    args = parser.parse_args()

    os.makedirs(os.path.dirname(os.path.abspath(args.db)), exist_ok=True)
    with sqlite3.connect(args.db) as conn:
        init_db(conn)
        if args.source:
            if not args.code:
                raise SystemExit("--code is required when --source is provided.")
            count = import_translation(
                conn,
                code=args.code,
                source_path=args.source,
                language=args.language,
                name=args.name,
                short_name=args.short_name,
                license_text=args.license,
                source_url=args.source_url,
            )
            print(f"Imported {count} verses for {args.code} into {args.db}")
        else:
            print(f"Initialized database schema and 66 books in {args.db}")


if __name__ == "__main__":
    main()
