# Living Word — Bible Category and Offline Reader Implementation

## 1. Scope, authority and existing requirements

Act as a senior Flutter mobile developer, UI/UX designer, mobile UI/UX engineer, motion design specialist, SQLite data engineer and mobile performance optimization expert.

Implement the approved new Bible category in `christian_front_end`, using the existing pre-built Bible database. Read `docs/LIVING_WORD_IMPLEMENTATION.md` (or locate the existing master specification if its path differs) for brand, localization, navigation, accessibility, motion, performance and testing rules. This addendum takes precedence only for Bible-specific requirements where there is a conflict. Do not reimplement completed master-specification tasks, change unrelated features, redesign existing screens or introduce a second design system. Reuse `Ct` tokens, theme, components, navigation and existing user-data services wherever appropriate.

Inspect the actual repository before coding. Paths below are relative to `christian_front_end` unless otherwise stated. Confirm existing paths, schema, dependencies, route conventions and state-management APIs rather than assuming they exist exactly as described. Use `../bible/bible.sqlite`, `../bible/schema.sql` and `../bible/README.md` as the source of truth. Never modify `christian_back_end` or the original `../bible/bible.sqlite`; do not regenerate, edit, download or replace Scripture data. If a required source/configuration is missing, report the blocker and proceed with independent work. Do not invent Bible verses or silently substitute a different translation.

Decision priority: Scripture accuracy, data integrity and functional correctness; preservation of existing behavior; performance and accessibility; visual consistency; motion polish. Implement, test and report, not merely recommend.

## 2. SQLite database and repository

### 2.1 Asset and database lifecycle

- Copy `../bible/bible.sqlite` byte-for-byte to `assets/bible/bible.sqlite`; register the asset under `flutter.assets` in `pubspec.yaml`. Inspect and reuse the existing `sqflite` and `sqflite_common_ffi` dependencies; do not add unnecessary packages.
- Create or reuse a database service and repository, e.g. `lib/data/services/bible_database.dart` and `lib/data/repositories/bible_repository.dart`.
- On first use, extract the bundled asset into a Bible-specific file under the platform-appropriate `getDatabasesPath()` (or existing equivalent). Open the deployed copy read-only, with no creation/migration callbacks that modify Scripture. Use one reusable connection with concurrency-safe initialization. Avoid copying on every launch or opening duplicate connections.
- Detect asset changes using a reliable version or content fingerprint (e.g. bundled build-time SHA-256 or explicit asset manifest version); use byte length only as a supplementary sanity check. SQLite `user_version` alone is sufficient only if proven to change on every relevant asset update. Handle corrupt/missing copies by safely restoring the bundled asset. On updates, stage the replacement, validate it, close active handles, replace safely and reopen. Preserve the previous valid file on failed replacement where possible. Do not replace a database while queries are active; serialize initialization and updates.
- Keep user preferences, reading positions and bookmarks in separate writable storage. Never write to the bundled or deployed read-only Scripture DB. Updates and recovery must not erase user data. Do not access the network for reading, search, bookmarks or resume.
- Use `sqflite` on supported mobile targets and configure `sqflite_common_ffi` for host tests or existing supported desktop targets as appropriate. Do not change the app's supported platforms without approval. Handle unsupported SQLite features or initialization failures gracefully, with localized retry/error states rather than crashes.

### 2.2 Existing schema and translation integrity

Inspect `schema.sql` and `README.md`, then verify the actual database using read-only inspection. Expected schema from the supplied technical brief:

| Object | Expected columns / purpose |
| --- | --- |
| `translations` | `code`: `KHM1954` (km), `BSB` (en); verify metadata |
| `books` | `id` 1–66, `code` GEN–REV, `testament` OT/NT, `chapters`, `name_en`, `name_km` |
| `verses` | `translation_code`, `book_id`, `chapter`, `verse`, `text` |
| `v_verses` | Existing verse view; inspect definition before use |
| `verses_fts` | Existing FTS5 full-text index; inspect columns, tokenizer, joins and actual query capabilities |

- Use only `KHM1954` (Khmer Bible 1954) and `BSB` (Berean Standard Bible, English). Preserve all text and numbering exactly as stored. Do not add KJV, a parallel reader or extra translations.
- Expect 39 OT books and 27 NT books in canonical ID order. Read chapter counts and actual chapter/verse availability from the schema and data, not hardcoded assumptions.
- The brief reports different verse totals (31,086 vs 31,101) and occasional combined verses in KHM1954 (e.g. Ephesians 2:21–22 stored at verse 21). Verify counts per translation, rather than assuming a mapping. Do not assume one-to-one alignment, manufacture missing verses, split combined verse text, renumber, or treat every numbering difference as corruption. For a requested absent verse, show an honest localized message or a clearly indicated combined-verse reference only if verified by source metadata. Never highlight an unrelated verse as the requested one.
- Verify that both translations have all expected books, chapters and nonempty Scripture text; check integrity and representative first/last chapters. Document genuine source anomalies without altering the original data.
- Inspect README/license/attribution information and retain required notices. Make translation identification and copyright/attribution available in the reader or Bible information UI. Verify permission for bundled/offline redistribution and copy/share, especially KHM1954; if not documented, flag for owner verification before production distribution. Do not claim legal clearance or remove required attribution.

### 2.3 Repository API and performance

Use typed models and parameterized queries. Expose operations for translations, canonical books, book lookup, chapters, ordered chapter verses, verse lookup/reference and paginated search. Filter Scripture queries by selected translation, book and chapter; order verses numerically. Reuse existing indexes where possible; inspect query plans as needed. Do not load the entire Bible into memory or repeatedly query unchanged book metadata. Cache small metadata and, if useful, a bounded number of nearby chapters. Keep DB work asynchronous and avoid blocking UI; handle concurrent requests, rapid selection and stale results. Do not modify the supplied schema or rebuild FTS in the read-only DB.

## 3. Homepage and navigation integration

- Add one new first category, `Bible` / `ព្រះគម្ពីរ`, before Bible Study. Keep all existing category labels and relative order unchanged. Bible, Bible Study and Christian Library are separate categories.
- Inspect `lib/views/christian/screens/home_screen.dart`, `_CategoryGrid`, `categoryIcon` and `openCategory`. Integrate a local Bible category with the existing category model, grid and icon style; avoid duplicate tiles if an equivalent category exists. Use a suitable book/Bible icon consistent with existing icons. Do not require a backend category record or network response for the Bible tile to appear. Do not change backend tables.
- Add `/bible` inside the Home `StatefulShellBranch` in `lib/core/router/app_router.dart` (or equivalent existing structure). Use appropriate nested routes for book reader and Bible search, following existing route conventions and `CtShell` / `app_back.dart`.
- Main navigation remains visible on Bible book-list and Bible search screens. Hide it only while the immersive Bible reader is active (or temporary full-screen modal if existing conventions require). Use the appropriate navigator/shell visibility mechanism, not a second independently rendered navigation bar. Restore it on return.
- Use push/history-preserving navigation for book and result selection. A reader opened from search or a bookmark returns to its actual origin; preserve scroll/filter state. System back and native gestures close overlays first, then return to the previous applicable page. Never exit the app from a non-root Bible page. At root follow existing OS conventions. Do not add a global swipe handler that conflicts with horizontal chapter scrolling or vertical reading.
- All Bible functionality is accessible to guests and offline. Reuse existing bookmarks navigation if appropriate without forcing sign-in. Preserve account data isolation and existing workflows.

## 4. Approved Bible category layout: book list

The category screen is a single page with the following top-to-bottom layout:

1. Existing-style header with back control, localized Bible title and accessible search action.
2. Two single-line language tabs (segmented control): Khmer / `ភាសាខ្មែរ` first and English / `ភាសាអង់គ្លេស` second. Localize controls with the current app UI language, and use the actual translation's language for book names. A small translation identifier may be shown without clutter.
3. Compact Resume Reading entry if a valid previous reading position exists for the selected translation.
4. Scrollable list grouped under Old Testament (`គម្ពីរសញ្ញាចាស់`, 39 books) and New Testament (`គម្ពីរសញ្ញាថ្មី`, 27 books). Use canonical order, not alphabetical order. Each row shows the localized Bible book name (`name_km` for Khmer, `name_en` for English), number of chapters and a chevron. Use the existing `Ct` list/card design and spacing.
5. Existing main navigation bar remains visible.

Khmer is the initial Bible translation regardless of app locale. Restore the user's last explicit Bible translation choice on subsequent visits. Changing Bible translation must not change `localeProvider` or the global application language. The rest of the interface follows the app locale (Khmer is the app default). Keep separate list scroll states per translation where practical. No intermediate language-selection page or mandatory chapter-selection screen.

Tap a book to open the immersive reader directly at chapter 1. Use Resume Reading to reopen the saved position, or a search/bookmark link to open its exact reference. A quick-jump selector is an optional alternate path, not an extra required navigation step. Use Arabic numerals (1, 2, 3) for chapter and verse numbers in both Bible languages.

## 5. Approved Bible reader layout and interaction

### 5.1 Reading screen

- Top header: accessible Back, selected book name, current chapter/total chapters, a compact translation control, and a text-size control (Aa). Place quick chapter/book jump in an appropriate existing-style action or sheet; avoid crowding and preserve tap targets, especially for Khmer labels and narrow devices. Provide in-Bible search access without unnecessary navigation.
- Immediately below header: sticky horizontal chapter navigator (see 5.2).
- Below navigator: vertical scroll area displaying all verses of the selected chapter in numerical order, with each verse number visually distinct from its text. Align numbers in a compact leading column or equivalent approved layout with correct wrapped text alignment. No fake placeholders presented as Scripture.
- Previous/Next Chapter controls at the bottom of the chapter content; accessible labels and boundary handling. At chapter 1 or the final chapter of a book, disable the unavailable direction (or clearly labeled existing cross-book behavior if already implemented; do not silently jump books). No additional required chapter-picker screen.
- Hide the main navigation bar for immersive reading. Retain safe areas and accessible back/exit control; restore navigation on exit. No unnecessary banners or decorative features.

### 5.2 Sticky horizontal chapter navigator (core requirement)

- Single row, full available width, never wraps. List all chapter numbers `1..books.chapters` using the selected book. Support up to 150 chapters (Psalms) smoothly.
- Show as many buttons as fit device width; remaining chapter buttons are accessible by horizontal swipe/scroll. Use native momentum/inertial scrolling and natural deceleration. Align/snapping to chapter-button boundaries after a swipe when practical, without large jumps, mandatory page-sized snapping, or interference with the user's gesture. A partial edge button or subtle affordance may indicate more content.
- The active chapter has a Deep Emerald background and Warm Ivory text in light mode; use an equivalent accessible selected style in dark mode (e.g. emerald with ivory outline or theme-provided high-contrast state). Unselected buttons use neutral theme surfaces. Maintain clear active state with semantics, not color alone.
- Tapping a number selects and loads that chapter immediately; scroll reading content to its beginning unless restoring a saved/target verse. Horizontal browsing alone does not change the active chapter. Use accessible previous/next arrow affordances if they fit; do not duplicate controls or sacrifice the single-line selector.
- Keep the selector pinned while the user scrolls verses vertically. Automatically reveal the active chapter when changed by a tap, quick-jump, previous/next, resume or search result. Do not force-scroll back to it while the user is manually browsing the selector.
- Gesture input stays responsive; no horizontal/vertical gesture conflicts, no accidental route pop, no repeated selection, no stale chapter displayed after rapid taps. Use the existing motion system and framework scroll physics. Avoid unnecessary layout work for large chapter counts.

### 5.3 Quick Chapter Jump and translation switching

Provide a compact, accessible bottom sheet or dialog for quick jumps: OT/NT tabs, canonical book list in selected translation, and chapter grid for the selected book. Allow direct numeric chapter selection/entry where useful; validate range. Jump to the selected chapter without stacking redundant reader screens. This is supplementary to the primary single-row navigator.

Switch translation directly from the reader without returning to the category list. Retain the current book and chapter if available; preserve the verse/reading anchor only if reliable, otherwise use the chapter beginning or nearest verified anchor with clear behavior. Do not claim verse-level equivalence across translations. Update labels, typography, reference and content together. Persist the explicit selection. Handle rapid switching, search results and missing references safely.

## 6. Typography, theme, localization and motion

Reuse `lib/views/christian/ct.dart`, existing `Ct` design tokens and global Light/Dark/System appearance. Do not add a separate Bible theme setting. Add Bible-specific semantic tokens only where needed, centrally.

| Element | Light | Dark |
| --- | --- | --- |
| Reader background | `#FAF7F0` | `#101D18` |
| Verse text | `#26332D` | `#F5E8CD` |
| Verse number accent | `#96713A` (adjust darker if needed for AA) | `#D4B478` |
| Selected chapter | `#173D32` / `#F5E8CD` text | Accessible selected token, ivory text/outline if needed |

- Prefer Noto Serif Khmer for Khmer reading and Noto Serif for English, if compatible with the existing app and fonts are legally redistributable. Reuse already bundled suitable fonts first. Ensure offline availability; do not rely on runtime font downloads. Use existing interface fonts for controls.
- Default reading text size 18 logical px; provide accessible small/medium/large settings (e.g. 15/18/22) or existing adjustable control; respect system font scaling, Khmer shaping, wrapping and comfortable ~1.8 line height as a starting point. Avoid clipping tall Khmer glyphs, fixed-height verse containers and cramped text. Preserve reader anchor when font size or orientation changes where practical.
- Verse numbers must be easily identifiable; use accent color, weight and separation, not color alone. Validate WCAG AA contrast on actual backgrounds (normal text 4.5:1). Adjust accent as necessary using existing theme conventions. Do not use inaccessible brand colors solely for aesthetics.
- Add localization keys to `lib/l10n/app_en.arb` and `lib/l10n/app_km.arb`, then regenerate l10n. Include Bible title, testament labels, language controls, chapter(s), search, quick jump, resume, copy/share/bookmark, size, attribution, empty/error states, accessibility labels and other new UI. Book names and Scripture text come from the database, not translation ARB files. Global Khmer-first behavior remains unchanged.
- Reference priority: Apple TV, then Apple Music, then Netflix (motion only, never copying visual layouts). Reuse master-specification motion tokens: touch 80–120 ms, microinteractions 100–180 ms, content fade 150–250 ms, screen 250–350 ms, bottom sheet 250–350 ms; apply 150–250 ms restrained chapter transitions where appropriate. Do not add artificial loading delays. Use native physics, ease/spring tokens, interruptible transitions and immediate input feedback. Respect reduced motion and system text scaling. No expensive blur, bouncing, parallax or animation-driven lag.

## 7. Eight approved additional features

### 7.1 Resume Reading

Persist last-read translation, book ID/code, chapter and a stable verse anchor plus optional intra-verse offset. Use existing `SharedPreferences` / user-data service for small preferences; save a separate last-read position per translation and the most recent translation choice. Debounce scroll-related writes and flush at appropriate route/lifecycle boundaries. Restore after layout is ready, without jumping on each rebuild. Validate stored references against updated DB and recover gracefully if missing. Avoid arbitrary overwrites when switching languages or leaving search. Reopen from the Resume Reading entry. Preserve existing Christian Library progress independently.

### 7.2 Adjustable Font Size

Implement the Aa control and persist reading-size preference. Apply immediately, support system font scale, and preserve current reading position. Do not change global app typography or Christian Library settings unless the existing shared preference is intentionally designed for both and user choice is preserved.

### 7.3 Offline Bible Reading

Bundle both complete translations; book browsing, chapter reading, search, resume, bookmarking and copying must function in airplane mode after installation, including first open. Sharing uses the platform share sheet; sending to external services may require connectivity. No runtime Scripture download, API, account or remote font dependency. Show localized recovery if asset extraction fails.

### 7.4 Previous / Next Chapter

Provide the controls in section 5.1, update active chapter and reveal it in the navigator, move reading content to chapter start, and handle first/last chapter boundaries. Keep the same reader route and translation. Test repeated rapid taps.

### 7.5 Verse Copy & Share

Use a verse tap/long-press or existing selection pattern to expose a compact action sheet with Copy and Share; support selecting multiple verses if the existing interaction pattern allows, without adding complex unapproved workflows. Format exact stored text plus book, chapter, verse reference/range and translation identifier; include required source notices where applicable. Preserve Unicode. Use platform clipboard/share APIs and localized success/error feedback. Do not invent missing verses or mislabel combined verses. No network required for copying or composing share text. Verify redistribution/excerpt permissions as in 2.2.

### 7.6 Verse Bookmark

Allow saving/removing a verse from the action sheet and clearly indicate bookmark state. Provide an accessible way to find and reopen saved Bible verses, preferably via the existing Bookmarks UI with a Bible type/filter (or a compact Bible bookmark list if integration is not supported). Persist a stable identity such as `(translation_code, book_id, chapter, verse)` in a separate writable user-data store; deduplicate, preserve other bookmark types, and resolve current text from the DB. Support local guest use and account isolation according to existing architecture; do not introduce cloud synchronization or backend changes. Handle missing references after DB updates gracefully. Do not write to `bible.sqlite`.

### 7.7 Bible Search

- Provide an in-Bible search page or existing-style search view, scoped by default to the currently selected translation; display which translation is searched. Support keyword/phrase and Scripture reference input (e.g. `John 3:16`, `GEN 1:1`, Khmer book names and supported Khmer/Arabic digits where practical). Parse references before keyword FTS and validate against actual book/chapter/verse data. Support recognized names/codes rather than guessing an ambiguous reference.
- Use `verses_fts MATCH` with bound parameters and safe literal/phrase escaping for user text. Inspect FTS schema and join to verse metadata using verified keys; filter translation correctly. Handle punctuation, quotes, empty input, malformed FTS syntax and Khmer combining characters. Normalize search input only as appropriate; never alter stored Scripture text.
- Verify actual Khmer matching with meaningful queries: whitespace/token segmentation may prevent expected substring matches depending on tokenizer. Provide a safe, parameterized, escaped `LIKE`/substring fallback over the existing translation-scoped verse table for unsupported FTS5, unsuitable Khmer tokenization or appropriate literal queries with no matches. Do not modify/rebuild the read-only index. Debounce, paginate/bound results, cancel/ignore stale requests, and measure fallback responsiveness. Do not silently treat FTS errors as valid empty results.
- Show book/chapter/verse reference, translation and text snippet; use accessible match emphasis if reliable. Tapping a result opens the correct reader route/translation/chapter, scrolls to and temporarily emphasizes the verified verse after rendering. This emphasis is search/navigation feedback, not a persistent verse-highlighting feature. Return to the search page with query/results/scroll position intact. No network or global search changes required.

### 7.8 Quick Chapter Jump

Implement the supplemental picker in section 5.3, including fast navigation to high chapter numbers such as Psalms 119 or 150. Validate all ranges from the actual DB. Keep the selected chapter visible in the sticky navigator.

## 8. Implementation sequence and verification

1. Audit repository, existing master spec, `Ct`, routing, local persistence, localization, bookmarks and SQLite dependencies. Inspect supplied source DB/README/schema read-only; record baseline tests and actual translation counts. Identify blockers and plan changes.
2. Bundle verified asset, implement safe read-only lifecycle, repository/models and database tests. Validate offline first open and asset update preservation.
3. Integrate Bible tile, routes, localized book list and reader; implement sticky chapter navigator and navigation visibility/back behavior.
4. Implement all eight features, translation switching, theme/accessibility, motion and performance. Reuse existing architecture and keep unrelated features unchanged.
5. Run `flutter gen-l10n`, `flutter analyze`, `flutter test` from `christian_front_end` and applicable platform builds/tests. Add focused repository unit/integration tests using `sqflite_common_ffi` for host testing where supported (use temporary copies/test fixtures, never mutate original DB) and widget tests with repository injection/fakes where appropriate. Run available real-device/emulator checks; record actual environment. Compare baseline failures separately; do not suppress tests/lints to obtain a pass.

### Acceptance checklist

- Bible first on Home, all other categories remain intact; available even without backend/network; no backend changes or source DB modifications.
- Clean first use shows Khmer; both translations list 39 OT/27 NT books in canonical order with accurate chapter counts. App locale is independent of Bible selection; preferences persist.
- Both translations open correct first/last chapters and real verses from database, ordered by stored numbering. Verify known versification differences (e.g. Ephesians 2:21–22) against source; no fabricated rows or forced equivalence.
- Book selection directly opens reader; chapter bar is sticky, one-line, horizontally scrollable, naturally responsive and usable on narrow screens. Test Psalms 150, quick-jump, rapid chapter switching and boundary controls. Selection and displayed content always agree.
- Reader has correct verse-number contrast, no Khmer clipping/overflow, readable fonts, dark/light/system support, font size persistence, system scaling and reduced motion. Test landscape layout without forcing video fullscreen behavior onto reader.
- Reader hides main navigation, book list and search retain it; back restores actual origin and scroll state. Test Home → Bible → book → back; search → result → back; bookmark → reader → back; sheet → back; native/system gestures. No premature app exit.
- Resume restores book/chapter/translation/anchor after restart; language switching works without stale results or changing global locale. Guest bookmarks persist, deduplicate, reopen and survive Bible asset updates; other user data remains intact.
- Airplane-mode first launch and subsequent reading/search/bookmark/copy work. Confirm safe replacement of bundled DB copy, no writes to Scripture DB, and original Bible file unchanged (compare checksum if available).
- Search verifies actual Khmer/English terms, references, punctuation, absent/combined verses, empty results, FTS capability/fallback, correct translation filtering and accurate target scrolling. Copy/share preserves exact text/reference/attribution. No new parallel reader or persistent highlighting.
- Existing functionality (video, navigation, authentication, Christian Library, theme, language settings, other bookmarks and categories) has no new regressions. No unnecessary dependencies, network calls or excessive memory use. Measure chapter opening, search and scrolling on available devices; target master-specification performance goals, not fabricated FPS.

## 9. Final report

Provide a concise checklist of completed/partial/blocked requirements, modified files, route and storage architecture, verified schema/translation counts/known source anomalies, FTS support and Khmer fallback behavior, database asset size and update strategy, tests/lint/build results, devices and performance measurements where available, and unresolved risks (including redistribution/attribution verification). Explicitly distinguish tests actually run from untested behaviors. Never claim real-device checks or legal clearance without evidence. Do not deploy or alter the backend or original Bible DB. Update existing implementation progress documentation if present.
