PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS translations (
    code TEXT PRIMARY KEY,
    language TEXT NOT NULL CHECK (language IN ('en', 'km')),
    name TEXT NOT NULL,
    short_name TEXT NOT NULL,
    license TEXT NOT NULL,
    source_url TEXT,
    is_loaded INTEGER NOT NULL DEFAULT 0,
    verse_count INTEGER NOT NULL DEFAULT 0,
    updated_at TEXT NOT NULL DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS books (
    id INTEGER PRIMARY KEY,
    code TEXT NOT NULL UNIQUE,
    testament TEXT NOT NULL CHECK (testament IN ('OT', 'NT')),
    chapters INTEGER NOT NULL,
    name_en TEXT NOT NULL,
    name_km TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS verses (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    translation_code TEXT NOT NULL REFERENCES translations(code) ON DELETE CASCADE,
    book_id INTEGER NOT NULL REFERENCES books(id),
    chapter INTEGER NOT NULL,
    verse INTEGER NOT NULL,
    text TEXT NOT NULL,
    UNIQUE (translation_code, book_id, chapter, verse)
);

CREATE INDEX IF NOT EXISTS idx_verses_chapter
    ON verses (translation_code, book_id, chapter, verse);

-- Full-text search index for searching verses in English or Khmer
CREATE VIRTUAL TABLE IF NOT EXISTS verses_fts USING fts5(
    text,
    content='verses',
    content_rowid='id',
    tokenize='unicode61'
);

CREATE TRIGGER IF NOT EXISTS verses_ai AFTER INSERT ON verses BEGIN
    INSERT INTO verses_fts(rowid, text) VALUES (new.id, new.text);
END;

CREATE TRIGGER IF NOT EXISTS verses_ad AFTER DELETE ON verses BEGIN
    INSERT INTO verses_fts(verses_fts, rowid, text) VALUES ('delete', old.id, old.text);
END;

CREATE TRIGGER IF NOT EXISTS verses_au AFTER UPDATE ON verses BEGIN
    INSERT INTO verses_fts(verses_fts, rowid, text) VALUES ('delete', old.id, old.text);
    INSERT INTO verses_fts(rowid, text) VALUES (new.id, new.text);
END;

CREATE VIEW IF NOT EXISTS v_verses AS
SELECT
    v.id,
    v.translation_code,
    t.language,
    t.short_name AS translation_short_name,
    b.id AS book_id,
    b.code AS book_code,
    b.testament,
    b.name_en AS book_name_en,
    b.name_km AS book_name_km,
    v.chapter,
    v.verse,
    v.text
FROM verses v
JOIN books b ON b.id = v.book_id
JOIN translations t ON t.code = v.translation_code;
