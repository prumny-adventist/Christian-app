# Bilingual Bible Database (`bible.sqlite`)

Standalone SQLite database ready for your Flutter app (or backend) to read Bible chapters in English or Khmer and search verses via SQLite FTS5.

## Files
- `bible.sqlite` — SQLite database with schema, 66 canonical books (English + Khmer names), and imported verses.
- `schema.sql` — Complete SQLite schema (`translations`, `books`, `verses`, `verses_fts`, and `v_verses` view).
- `import_bible.py` — Reusable importer for eBible VPL XML/ZIP files or CSV files.

## Loaded Translations
- **`BSB` (`en`)**: *Berean Standard Bible* — **Public Domain** (`31,086` verses loaded from `ebible.org/engbsb/`).
- **`KHM1954` (`km`)**: *ព្រះគម្ពីរខ្មែរបកប្រែចាស់ ១៩៥៤ (Khmer Standard Version 1954)* — **Bible Society in Cambodia** (`31,101` verses loaded from `ebible.org/khm-h/`).

## Importing Additional Translations Later
Prepare either an eBible VPL XML/ZIP file or a UTF-8 CSV with columns `book_code,chapter,verse,text` (using standard 3-letter codes `GEN`..`REV` from the `books` table), then run:

```bash
python3 bible/import_bible.py --code KHM1954 --source /path/to/khmer_bible.csv
```

To add a different translation (e.g., `KJV` or another Khmer edition):

```bash
python3 bible/import_bible.py \
  --code KJV \
  --language en \
  --name "King James Version" \
  --short-name KJV \
  --license "Public Domain" \
  --source /path/to/eng-kjv2006_vpl.zip
```

## Example Queries

```sql
-- List available loaded translations
SELECT code, language, short_name, name, verse_count
FROM translations
WHERE is_loaded = 1;

-- List all 66 books with English and Khmer titles
SELECT id, code, testament, chapters, name_en, name_km
FROM books
ORDER BY id;

-- Read John chapter 1 in a chosen translation
SELECT verse, text
FROM v_verses
WHERE translation_code = 'BSB' AND book_code = 'JHN' AND chapter = 1
ORDER BY verse;

-- Full-text search across loaded verses
SELECT v.book_code, v.book_name_en, v.book_name_km, v.chapter, v.verse, v.text
FROM verses_fts f
JOIN v_verses v ON v.id = f.rowid
WHERE verses_fts MATCH 'for God so loved'
LIMIT 10;
```
