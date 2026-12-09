# Living Word — Implementation Specification

## 1. Role, scope and decision priorities

Act as a senior UI/UX designer, brand identity specialist, mobile UI/UX engineer, motion design specialist, mobile performance optimization expert and senior mobile application developer.

Implement the requirements in the existing application, not a new app. Inspect the repository, framework, architecture, dependencies, routes, data model, media players, localization, authentication and existing design system before changing code. Reuse existing components and services. Do not stop at recommendations.

Preserve all unaffected layouts, screen structures, component dimensions, spacing, functional icons, navigation destinations, user workflows, features, business logic, API integrations, content, database relationships and user data. The explicit branding, category, About Us, settings, authentication, navigation and playback changes below are exceptions. Temporary animation transformations must return to their intended resting appearance. Avoid unrelated refactoring, dependencies, visual elements or features.

Decision priority: (1) functional correctness, security and data integrity; (2) preservation of existing UI and functionality except approved changes; (3) performance and responsiveness; (4) usability and accessibility; (5) brand consistency; (6) motion quality and polish. Never sacrifice correctness or responsiveness for effects.

## 2. Brand identity and homepage header

| Element | Approved value |
| --- | --- |
| English name | Living Word |
| Khmer name | ព្រះបន្ទូលរស់ |
| English tagline | Discover Truth. Grow in Faith. |
| Khmer tagline | ស្វែងរកសេចក្តីពិត និងរីកចម្រើនក្នុងជំនឿ |
| Identity | Independent, Christ-centered, Scripture-based Christian digital ministry |
| Personality | Peaceful, loving, trustworthy, welcoming and inspiring |
| Style | Minimalist, modern, elegant, timeless, lightweight and content-first |
| Audience | Christians across denominations and people seeking God in Cambodia |

Use the provided assets without modifying their geometry, proportions or colors:

- `living-word-app-icon.png` / `living-word-app-icon.svg`: primary icon, Deep Emerald background with Warm Ivory symbol.
- `living-word-alternative-icon.png` / `living-word-alternative-icon.svg`: inverse color alternative for better contrast where appropriate.

Use platform-appropriate launcher icons, metadata and splash branding. Use SVG where supported; do not distort or recolor the logo. Locate the assets in the repository or ask for their paths if missing; do not invent replacements.

Replace the homepage top-left greeting (e.g. “Good afternoon, Peace be with you”) with the brand icon and localized app name. Preserve header alignment, surrounding controls and height as much as possible. Update branding consistently across the app and relevant metadata.

## 3. Visual design, colors and appearance

Centralize visual tokens using the existing theme architecture. Avoid per-screen hardcoding. Preserve existing component geometry and spacing unless needed for an explicitly requested change or accessibility.

| Token | Hex | Usage |
| --- | --- | --- |
| Primary / Deep Emerald | `#173D32` | Branding, primary actions, selected states, active navigation, headings on light surfaces, featured and daily verse cards |
| Secondary / Warm Ivory | `#F5E8CD` | Secondary surfaces and actions, highlights, text/icons on emerald, alternative branding |
| Light background | `#FAF7F0` | Main light-mode background |
| Light surface | `#FFFFFF` | Cards and containers |
| Light primary text | `#173D32` | Primary text and headings |
| Light secondary text | `#63736B` | Supporting information |
| Light border | `#E2DED3` | Subtle dividers and borders |
| Dark background | `#101D18` | Main dark-mode background |
| Dark surface | `#1C3028` | Dark cards and containers |
| Dark primary text | `#F5E8CD` | Main dark-mode text |
| Dark secondary text | `#A9B8AF` | Dark supporting information |

Define appropriate dark borders, accessible active states and semantic success, warning, error and info tokens. Use emerald selectively; keep reading surfaces calm. Ensure applicable WCAG AA contrast; do not use emerald text on dark surfaces if contrast is insufficient. Centralize typography, spacing, radii, component styles and elevation as well.

### Appearance settings

Add or complete an appearance setting in Profile/Settings: Light (ផ្ទៃភ្លឺ), Dark (ផ្ទៃងងឹត), System (តាមប្រព័ន្ធ). Default to System for users without a stored choice. Persist the choice, apply immediately without restart and follow device theme changes in System mode. All screens, readers, media controls, navigation and dialogs must support both themes, including platform system bars where applicable. Preserve original image/video/publication colors. No simple inversion or flashing; use subtle efficient transitions if appropriate.

## 4. Localization, typography and accessibility

- Khmer is the first-launch default regardless of device language; keep English selectable through language settings. Preserve existing explicit language choices across updates. Persist preferences; update the UI consistently when switched.
- Localize all interface labels, headers, controls, dialogs, error messages, settings, authentication and About Us in both languages. Use centralized localization files. Preserve original publication/media language unless an authorized translation exists.
- Use the exact approved category labels in section 6. Other Khmer translations should be natural and consistent with Cambodian Seventh-day Adventist terminology; flag uncertain theological wording for review.
- Evaluate existing fonts first. Suggested fonts: Inter for English, Noto Sans Khmer for Khmer UI, Noto Serif Khmer for long-form reading where appropriate. Avoid unnecessary font files/weights.
- Support proper Khmer Unicode shaping, natural wrapping, comfortable line heights, system font scaling, screen readers, reduced motion and accessible focus/labels. Target minimum touch areas of 44 pt on iOS and 48 dp on Android. Maintain platform-appropriate contrast and safe areas.

## 5. Profile: About Us and Help & Feedback

### About Us (អំពីយើង)

Create a dedicated scrollable page accessible from Profile, with localized Khmer and English content. Use the existing design language and the following hierarchy: logo/name/tagline, positioning/introduction, vision, mission, core values, objectives, content sources and theological foundation. Use small elegant icons for values; avoid oversized cards and excessive decoration.

**Positioning:** Living Word is an independent, Christ-centered digital ministry dedicated to sharing the everlasting gospel, revealing biblical truth and nurturing spiritual growth. Through biblical education, inspiring messages, Christian music, health education and spiritual resources, Living Word helps individuals and families deepen their relationship with Jesus Christ and live according to God's Word. Rooted in Scripture and Seventh-day Adventist teachings, Living Word welcomes people from all Christian backgrounds and everyone seeking to know God.

**Vision:** To see lives transformed through the everlasting gospel of Jesus Christ and to build a spiritually growing community in Cambodia grounded in biblical truth, faith, hope and love.

**Mission:** To make God's Word accessible, engaging and meaningful through digital technology, empowering individuals and families to discover biblical truth, strengthen their faith and develop a closer relationship with Jesus Christ.

**Core values:**

- Faith (ជំនឿ): Trusting God and living according to His Word.
- Truth (សេចក្តីពិត): Seeking and sharing biblical truth.
- Hope (សេចក្តីសង្ឃឹម): Finding assurance in salvation and the promised return of Jesus Christ.
- Love (សេចក្តីស្រឡាញ់): Reflecting Christ's character through compassion and service.
- Spiritual Growth (ការរីកចម្រើនខាងវិញ្ញាណ): Growing daily in faith, knowledge and relationship with God.

**Objectives:**

1. Share the everlasting gospel with people across Christian denominations and those seeking God in Cambodia.
2. Strengthen biblical understanding, faith, spiritual growth and Christian living through resources grounded in Seventh-day Adventist teachings.
3. Expand the reach of the Adventist message, support evangelism and encourage spiritual commitment and church membership growth through biblical education and personal conviction.

**Content sources and theological foundation:** Living Word is an independently developed Christian digital ministry. Its content and spiritual resources are sourced from Seventh-day Adventist teachings, ministries and publications. The application welcomes users from all Christian backgrounds and is committed to sharing biblical education with respect, love and transparency. Do not imply official operation by or affiliation with the Seventh-day Adventist Church.

### Help & Feedback (ជំនួយ និងមតិកែលម្អ)

Display `say.prumny@gmail.com` in Profile's Help & Feedback section. Make it selectable/copyable and clickable using the device email client with recipient prefilled. Handle absence of an email client gracefully. Do not introduce live chat or ticketing.

## 6. Categories and content structure

| Existing category | English label | Khmer label |
| --- | --- | --- |
| Bible Study | Bible Study | ការសិក្សាព្រះគម្ពីរ |
| Bible Discussion | Bible Discussions | កិច្ចពិភាក្សាព្រះគម្ពីរ |
| Preach | Sermons | សេចក្តីអធិប្បាយ |
| Health | Health Education | អប់រំសុខភាព |
| Testimonies | Testimonies | ទីបន្ទាល់ |
| Christian Song | Christian Song | ចម្រៀងសរសើរតម្កើង |
| Sabbath School | Christian Library | បណ្ណាល័យគ្រីស្ទាន |
| Youth Activities & Evangelism | Unchanged | Unchanged |
| Daily Bible Verse | Unchanged | Unchanged |
| TV & Radio | TV | ទូរទស្សន៍ |

Apply labels consistently across homepage, navigation, categories/subcategories, search, bookmarks, detail pages, localization and CMS/admin where applicable. “Unchanged” means retain the current actual label, not the word Unchanged. Preserve IDs, relationships, reading history, saved items and existing content. If a migration is necessary, make it safe, repeatable and backward-compatible where possible; never destructively recreate records.

### Christian Song

Keep both existing subcategories. For the Christian Song subcategory, retain English `Christian Song` and change Khmer only to `ចម្រៀងសរសើរតម្កើង`. Leave the other subcategory unchanged in both languages.

### Christian Library

Rename the Sabbath School parent and provide two subcategories:

1. **Sabbath School Lessons (មេរៀនថ្ងៃបរិសុទ្ធ)**: organize by year descending, then quarter descending (Q4, Q3, Q2, Q1). Display published/available quarters only; prioritize the latest published quarter. Use structured year/quarter metadata, not title parsing for ongoing sorting. Automatically accommodate future years and quarters. Localize labels and preserve weekly lesson order within a quarter, existing content, bookmarks, reading progress, resume reading, reader and page-turn behavior.
2. **Christian Books (សៀវភៅគ្រីស្ទាន)**: support Adventist books such as The Great Controversy, The Story of Redemption, Christ's Object Lessons, Steps to Christ, The Desire of Ages and devotionals. Reuse the existing reader; support future authors, languages and collections. Examples are not instructions to publish dummy content or import copyrighted files. Publish only authorized materials.

### TV

Remove Radio-specific tabs, listings, controls and navigation from the former TV & Radio page. Clean up obsolete routes/labels where safe and close resulting layout gaps. Preserve live TV playback and shared audio components used by music or other features. Retain stored radio data unless explicitly authorized to delete it; do not destroy unrelated features.

## 7. Authentication and account management

Implement real, secure authentication using the existing backend/provider where available. Avoid introducing another service without technical justification. Allow guest browsing of public content.

- Sign Up: full name, email, password and confirmation, password visibility, validation, duplicate handling, loading/errors, link to Sign In and email verification where supported.
- Sign In: email/password, password visibility, password recovery, link to Sign Up, Continue with Google.
- Google: official SDK/OAuth and backend token validation; support registration/sign-in, authorized name/email/photo, secure account linking, cancellation/errors, expired sessions and secure session persistence. Never hardcode secrets or trust client claims alone. Identify missing OAuth/backend credentials/configuration and document exact setup; do not simulate authentication.
- Profile: show appropriate sign-in/up options for guests; authenticated users see name, email, photo when available, sign-out and appropriate account management/deletion. Protect authenticated endpoints and user data; use platform-appropriate secure session storage. Preserve local bookmarks, progress and preferences on migration/sign-in; avoid destructive or cross-account merges.
- Localize all auth screens and errors in Khmer/English and support both themes. Follow applicable platform distribution and authentication requirements; flag any additional provider or account-deletion prerequisites for review.

## 8. Navigation and critical bug fixes

### Persistent navigation

Keep the existing main navigation visible across most pages: Home, categories/subcategories, video lists and standard player pages, Christian Library, search, bookmarks, Profile, Settings, About Us and Help & Feedback. Reuse a centralized shell where compatible. Preserve current navigation items and visual design.

Hide it on the immersive book-reading page and temporarily during fullscreen video; restore on exit. Provide accessible back/exit controls. Do not force navigation onto authentication flows if inappropriate for their existing structure.

### Swipe-back bug (critical)

Reproduce: after selecting a main-navigation page, swiping back exits the app rather than returning to the previous page. Inspect route replacement, stack clearing, nested navigators and gesture handlers. Maintain navigation history between destinations; system back and native gestures should return to the prior applicable page. Close modal/dialog/bottom sheet/fullscreen first. Exit only at the appropriate root according to OS conventions. Restore scroll/page state where practical. Avoid global gestures that conflict with carousels, reader swipes, media controls or OS gestures. Test repeated and rapid navigation, nested routes and interrupted gestures.

### Homepage video playback bug (critical)

Reproduce: tapping a video on Home opens its player but does not play until it is tapped again in the list. Pass the correct ID/source and selected metadata into the player route; initialize once, wait for readiness, request playback and highlight the selected item. Display correct title, thumbnail, description and metadata. The user must not have to reselect the video. Respect embedded-player and platform autoplay restrictions; if blocked, offer a functional play control for the already selected video. Handle loading, buffering, errors, rapid selections, stale callbacks and resource disposal. Verify category, search and bookmark entry points as well.

### Automatic landscape fullscreen

While watching a video, rotating portrait to landscape should automatically enter landscape fullscreen where supported. Rotating back to portrait should restore the player page and navigation. Preserve media identity, position, play/pause and audio state without unnecessary reloads or duplicate players. Provide manual fullscreen controls, safe-area/aspect-ratio handling and back-to-exit-fullscreen first. Respect OS orientation locks and embedded-player restrictions. Do not force orientation on unrelated pages. Test embedded video and live TV where supported; document limitations rather than bypassing policies.

## 9. Motion and interaction design

### Reference priority (motion/behavior only, never copy visual designs)

1. **Apple TV**: cinematic but restrained motion, fluid screen transitions, seamless card-to-detail and reverse transitions, natural scrolling/navigation, visual continuity, expansion/collapse.
2. **Apple Music**: sophisticated microinteractions, seamless media/mini-player transitions, gesture-driven feedback, artwork/background transitions where applicable.
3. **Netflix**: responsive horizontal carousels, smooth discovery, category navigation, content/image loading and media interactions.

When patterns conflict, prioritize Apple TV, then Apple Music, then Netflix.

### Audit and enhance applicable existing interactions

Screen and shared-element transitions; card/detail transitions; touch/button feedback; horizontal/vertical scrolling and carousels; gestures/swipes/back; tabs and bottom navigation; modals/dialogs/bottom sheets; media/mini-player expansion and collapse; artwork; image/content loading and skeletons; expandable components; state changes; pull-to-refresh; search; content appearance/disappearance; reader page-turns; theme switching; orientation/fullscreen; authentication transitions. Do not add features just to demonstrate animation.

Motion must convey state, feedback or navigation. Make animations interruptible, reversible and responsive to input. Synchronize gesture animations with finger movement and use natural acceleration/deceleration. Avoid flicker, layout shifts, excessive bouncing/scaling/parallax, artificial loading, decorative effects and interaction blocking.

### Timing and easing tokens (initial, flexible defaults)

| Interaction | Duration |
| --- | --- |
| Touch feedback | 80–120 ms |
| Microinteractions | 100–180 ms |
| Card scaling | 150–200 ms |
| Content fade-in | 150–250 ms |
| Tab transitions | 200–250 ms |
| Screen transitions | 250–350 ms |
| Bottom sheets | 250–350 ms |
| Shared-element transitions | 300–400 ms |
| Media player expansion/collapse | 300–450 ms |

Use ease-out for entry, ease-in for exit, ease-in-out for continuous transitions as appropriate, and critically damped/tuned springs for gestures. Avoid overshoot. Accept user input before animations finish. Adjust based on usability and measurements; never delay ready content to meet timing tokens.

Centralize duration/easing/spring tokens, screen/shared-element presets, gestures, touch feedback, component/loading motion, animation lifecycle and reduced-motion behavior in reusable primitives compatible with the current framework. Avoid hardcoded per-screen implementations.

## 10. Performance and resource management

- Target stable 60 FPS on supported devices; support 90/120 Hz where hardware, OS and framework allow. Optimize low-end, mid-range and flagship devices. These are targets, not guaranteed results.
- Minimize CPU/GPU/RAM/battery use, unnecessary rebuilds and expensive layouts. Prefer hardware-accelerated transforms/opacity and native/framework animation APIs where appropriate.
- Optimize image loading, decoding, sizing and caching; use lazy loading and list virtualization where suitable. Avoid duplicate loading, unnecessary requests and allocations, excessive blur/shadows, heavy assets and unnecessary dependencies or app-size growth.
- Dispose controllers, listeners and players safely. Suspend nonessential animation off-screen/in background; respect intended media lifecycle. Adapt costly effects to device capabilities and reduced-motion preferences.
- Simplify or remove animation that harms responsiveness. Never sacrifice functionality or accessibility for visual polish.

## 11. Implementation workflow

Work in small, coherent, testable phases. Inspect existing state first; skip redundant implementation where requirements already pass. Preserve unrelated work and do not revert user changes.

1. **Audit and baseline**: inspect repository; identify weaknesses; reproduce reported bugs; capture baseline tests, screenshots and performance where tools allow; establish prioritized plan.
2. **Critical fixes**: fix initial video playback and back navigation; verify existing behavior.
3. **Brand/content**: identity/assets/header, visual tokens, localization defaults, About Us, category changes, year/quarter library and TV-only page.
4. **Functional additions**: appearance, authentication, Help & Feedback, persistent navigation and orientation fullscreen. Validate persistence, security and data preservation.
5. **Motion/performance**: implement centralized motion primitives and applicable enhancements; optimize rendering and resources.
6. **Regression/validation**: run available tests, lint, type checks and builds; exercise all acceptance criteria; compare performance; resolve regressions. Do not deploy or perform destructive migrations without authorization.

## 12. Acceptance criteria and final report

Verify with actual tests where available:

- Correct app branding/assets/header, theme colors and About Us content; all category labels in both languages; Christian Song's other subcategory unchanged.
- Christian Library has both subcategories; lessons sorted year/quarter newest first and reading progress/order preserved; no radio in TV page, TV and unrelated audio still work.
- Khmer default on clean install, persistent language settings, correct Khmer rendering; Light/Dark/System and persistence, system changes and accessible contrast.
- Real email and Google authentication, registration/verification as supported, sign-in/out, recovery, session persistence, account controls, guest access and safe existing-data handling. No fake success.
- Correct help email and working copy/email action; navigation visible across applicable pages, hidden in reader/fullscreen and restored; system/native back returns to previous page rather than exits prematurely.
- Homepage video plays the selected item without reselecting (subject to platform autoplay restrictions); other entry points work; landscape fullscreen/portrait restoration preserve playback where supported; fullscreen back exits fullscreen first.
- Motion smooth, interruptible and reversible; rapid input and nested gestures do not cause regressions; reduced motion works; existing unapproved layout/functionality unchanged.

Report completed changes, modified files/screens, visual and motion system structure, tests/build results, known limitations, external configuration needs, unresolved risks and future optimizations.

For before/after performance, measure FPS, frame drops, CPU, GPU, memory, app size, startup, transitions and scrolling where available. Include device, OS, build type, scenario and measurement method; use comparable conditions. Clearly mark unmeasured metrics and untested behaviors. Do not invent results or claim real-device testing that did not occur.

The outcome: a secure, peaceful, premium, lightweight and maintainable Living Word app, with Apple TV-inspired motion, Apple Music-inspired media interactions and Netflix-inspired discovery, while retaining its own identity and existing UI structure.

## 13. Implementation progress checklist

Last updated 2026-12-07. `[x]` done and covered by automated tests or the analyzer where one applies; `[~]` done in code but not verified on a device; `[ ]` not done. Nothing here was tested on a real phone or tablet; "tested" below means `flutter analyze`, `flutter test` (326 tests passing) and the back-end PHPUnit tests named.

### Phase 1 — Audit and baseline
- [x] Repository inspected (Flutter app `christian_front_end`, Laravel API `christian_back_end`); plan ordered by the priorities in §1.
- [x] Baseline captured: back-end suite has pre-existing failures that have nothing to do with this work (old category slugs removed by the 2026-12-04 taxonomy migration, GD and ffmpeg missing in the `php:8.5-cli` test container). Front-end suite was green before and after.
- [ ] Baseline screenshots and performance numbers: not captured (no device or profiler run).

### Phase 2 — Critical fixes (§8)
- [~] Homepage video plays the selected item without reselecting: the controller now remembers that play was asked for, tells a merely "cued" player to play, retries a load whose readiness wait ran out, and keeps the two timed nudges (`video_player_provider.dart`). Subject to platform autoplay rules; not verified on a device.
- [x] System/native back returns to the previous page: the shell keeps a tab history and a `BackButtonListener` walks it before the app may exit (`ct_shell.dart`); the player layer takes Back first to close a sheet, then leave full screen, then shrink to the mini player (`player_layer.dart`).
- [~] Swipe-back: the shell's branches keep their own navigators, so a swipe pops the page under the finger, not the app; not exercised on iOS hardware.

### Phase 3 — Brand and content (§2, §3, §4, §5, §6)
- [x] App icon from the supplied SVG, geometry and colours untouched: SVG kept in `assets/images/brand/`, rasters generated from the exact paths for Android mipmaps and adaptive icon, iOS AppIcon set, web icons and favicon, splash symbol on #173D32 for Android and iOS.
- [x] App name "Living Word" / "ព្រះបន្ទូលរស់" in Android manifest, iOS Info.plist, web manifest, notification channels and `appTitle`; tagline `appTagline` in both languages.
- [x] Homepage header: brand icon, localized name and tagline replace the greeting; search, language and profile controls kept.
- [x] Visual tokens (light and dark) in `Ct`/`CtPalette`, `AppColors` and `buildAppTheme`; auth, welcome and password-reset screens no longer force a light theme; player layer and live TV follow the theme.
- [x] Appearance: Light / Dark / System (ផ្ទៃភ្លឺ / ផ្ទៃងងឹត / តាមប្រព័ន្ធ), persisted, follows the system setting when System is chosen (tests: `profile_settings_test.dart`, `living_word_test.dart`).
- [x] Khmer is the default on a clean install and is persisted; a chosen language stays; installs from before the rule stay English (`living_word_test.dart`).
- [x] Every new string in `app_en.arb` and `app_km.arb`; Kantumruy Pro kept for both scripts.
- [ ] Khmer rendering, contrast and large text checked on a device: not done.
- [x] About Us page with the positioning, vision, mission, values, objectives and the non-affiliation sentence, in both languages.
- [x] Help & Feedback: `say.prumny@gmail.com` shown as selectable text, copy to clipboard, "Send an email" opens `mailto:` and falls back to copying with an explanation when no mail app opens (tests cover both paths).
- [x] Category labels renamed in both languages by migration `2026_12_07_000001_living_word_labels_and_christian_library.php`; Christian Song's `christian-song` subtag is "ចម្រៀងសរសើរតម្កើង" in Khmer, Special Song unchanged; app-side interest labels updated.
- [x] Christian Library: `collection` (lesson/book) and `author` on books, year/quarter optional for books; API `?collection=`; home splits `sabbath_school` and `christian_books`; CMS form, list and sidebar; push bodies name the collection (`ChristianLibraryTest.php`, `NewContentPushTest.php` pass).
- [x] Library screen with Lessons and Books tabs; lessons grouped by year newest first, quarters newest first; the last-read book (or the newest) at the top; reading progress storage untouched (`living_word_test.dart` covers the ordering).
- [x] TV page without radio; one live player that starts on the page and fills the screen sideways.

### Phase 4 — Functional additions (§7, §8)
- [x] Account deletion: `DELETE /api/me` removes tokens, avatar and user; confirmation dialog and sign-out in the app (`ChristianLibraryTest.php`).
- [x] Email sign-in, sign-up, password recovery, sign-out, guest access and session persistence: existing flows kept and re-themed; no fake success paths.
- [~] Google sign-in: the code path exists; it answers "coming soon" until `GOOGLE_CLIENT_IDS` is set on the server and the client IDs in the app config. External configuration needed.
- [ ] Email verification: the back-end has no verification step; not added (would be a new server feature).
- [ ] Token storage: Sanctum token still lives in shared preferences, as before; moving it to secure storage would add a dependency and was not asked for.
- [x] Persistent bottom navigation: profile and its sub-pages now live inside the Home tab's navigator; the bar is hidden in the reader, during full screen (`immersiveProvider`) and on sign-in pages, and comes back after.
- [~] Automatic landscape full screen: turning the phone while the video player is open or live TV plays fills the screen; the full-screen button and Back turn it upright; the player keeps playing because the same widget is moved, not rebuilt. Not verified on a device.

### Phase 5 — Motion and performance (§9, §10)
- [x] Central tokens in `lib/core/motion/motion.dart` (touch 100, micro 150, card 180, fade 200, tab 220, screen 300, sheet 300, shared 350, player 380 ms; ease-out in, ease-in out, ease-in-out for moves; zero when the system asks for reduced motion).
- [x] Applied to: the bottom bar's selection, the theme change, cover-image fades, the reader's shared transition, and the player growing between the mini player and the full page (`AnimatedPositioned`, interruptible, drag-aware).
- [ ] Wider audit of press feedback, card scale and sheet motion across every screen: not done.
- [x] No new packages; players and controllers disposed; live TV stops off-screen; orientation and system UI restored on leave.
- [ ] FPS, CPU, GPU, memory, app size, startup: unmeasured. No before/after numbers exist.

### Phase 6 — Regression and validation (§11, §12)
- [x] `flutter analyze`: no issues. `flutter test`: 326 passed (new `living_word_test.dart`; `profile_settings_test.dart`, `onboarding_view_test.dart`, `app_preloader_test.dart` updated for the new names and pages).
- [x] Back-end: `ChristianLibraryTest`, `NewContentPushTest`, `CustomerAuthTest` pass under `docker run --rm -v "$PWD":/app -w /app php:8.5-cli php vendor/bin/phpunit --no-coverage`. The full suite reports pre-existing errors (old categories, GD, ffmpeg) unrelated to this work.
- [ ] Builds: no release build (APK/IPA/web) was produced in this pass.
- [ ] Migration not run against the live database: `php artisan migrate` on the server is needed for the new labels and columns, and is left for an authorized deploy. The home cache key moved to `api:home:v4`, so no manual cache flush is needed.
- [ ] Back-end `.env` `APP_NAME` still reads "AMS E-Radio"; change it on the server when deploying.

### Known limitations and risks
- Verified on the Android 14 emulator (release APK, 2026-12-07): a video opened after the player had been closed stayed black, because the player widget reloads its page when mounted again with the same controller. Fixed by disposing the controller when the player closes (`video_player_provider.dart`); Home, category page and Episodes list now all start playback. Still unverified on hardware: orientation/full screen, immersive mode, swipe-back. Home now shows one "Christian Library" row (lessons then books) in place of the two subcategory rows.
- 2026-12-07, later: the Library loads every language (the app-language filter hid the English 2026 lessons from Khmer readers). The daily verse's Khmer text was filled for all 366 planned days from the Khmer Standard Version (ព្រះគម្ពីរខ្មែរបច្ចុប្បន្ន ២០០៥, ebible.org Browser Bible text), not translated; the app shows the verse in its own language and adds the Bible Society's required line "Text copyright © 1997, 2005 United Bible Societies" under Khmer verses (also in the shared text). The quotation stays under the 1,000-verse limit that needs written permission; `DailyVerse.khmerCredit` holds the line. Category tiles got icons matching their names (`message_circles`, `pulpit`, `heart_pulse`, `quote`, `library`). The video mini player is a compact bar again (small live video at the left, title, play/pause, close); the video is kept visible rather than hidden because YouTube's API terms forbid audio-only or hidden playback.
- 2026-12-08, on a Samsung Galaxy S26 Ultra (Android 17, release APK): onboarding, sign-in gate skip, Home (Khmer verse with credit line, category icons, Christian Library row with the 2026 lessons), a video opened from Home and from a category page, the mini player (pause, expand, swipe to dismiss, list scrolls clear of it), live TV, Library, Favorites gate and the language switch all work; no Flutter errors in logcat. Found: swiping over the interest chips on onboarding page 3 does not turn the page (the chip layer sits above the PageView); the Continue button still works. Not reached: screen rotation and frame-time measurement (a profile build is in `build/app/outputs/flutter-apk/app-profile.apk`).
- 2026-12-08, later: Home's video cards are Apple TV-style (`VideoCard` in `common.dart`): the 16:9 picture unstretched at the top, the same picture decoded at 24 px and blurred as a colour-matched extension below it, a progressive shade, and the title, description, length and date (or "n min left") over it; the play badge is gone from every thumbnail (`PlayBadge` removed). Horizontal rows (videos, Continue watching, books) use `CardSnapPhysics`: a fling runs its natural distance and then settles with a card flush to the leading edge, never between two (`test/card_snap_physics_test.dart`).
- 2026-12-08, later: Back follows one history (`lib/core/router/app_back.dart`). A page open in a tab closes first (the router's own stack, one per tab, kept while the tab is away); then the tabs come back in the reverse of the order they were opened (`TabHistory`, a tab opened again moves to the end rather than repeating); a first tab that is not Home (a notification opened it) goes Home; and on Home with nothing before it, Back puts the app behind the launcher (`moveTaskToBack` through the `christianity/screen` channel) instead of closing it, so it reopens where it was. `AppRouter.push` ignores a page already on top (a card tapped twice). Every in-app back arrow calls `context.back()`, which does exactly what the system button does, falling back to Home. Notification taps open their page over the current one (`GoRouter.open`) rather than replacing it; "Back to sign in" and a finished password reset return to the Login page under them (`returnTo`) rather than rebuilding the stack. Tests: `test/app_back_test.dart`. Not yet verified on the phone (it was unplugged when this was built).
- 2026-12-08, later: Home's section headers follow Apple TV: no "See all" button; a section with a page of its own has a muted chevron right after its title and the whole header opens that page (`SectionHeader.onTap` in `common.dart`; the "Categories" and "Continue watching" headers have no page and no chevron). The `ctSeeAll` string is gone. Rows show up to 20 cards (`kRowMax`; `_VideoRow`, `_BookRow` and Continue watching cap their lists), still built lazily with the snap physics; card pictures are decoded no wider than they are shown (`CoverImage.decodeWidth`, `BookCover.decodeWidth`), which is what keeps a 20-card row light on an older phone. Back end: `HomeController` `FEED_LIMIT` 10 → 20 and `BOOK_LIMIT` 6 → 10 per collection (lessons + books share one row), cache key `api:home:v5`. The container bakes the code in (no source mount), so the live API keeps sending 10 per row until the app image is rebuilt (`docker compose up -d --build app` in `christian_back_end`); not done, as a deploy. Tests: `test/section_header_test.dart`. Not verified on the phone (unplugged).
- 2026-12-08, later: the offline Bible (`Doc/LIVING_WORD_BIBLE_IMPLEMENTATION.md`). `assets/bible/bible.sqlite` is `../bible/bible.sqlite` byte for byte (SHA-256 `474800d7…5f3b`, 29.2 MB); it is copied once to the databases folder and opened read-only (`lib/data/bible/bible_database.dart`), replaced only when the bundled SHA changes or the copy is broken, staged and checked first. `BibleRepository` reads translations, books, chapters, verses and search; `bible_providers.dart` keeps the Bible choice (Khmer first, separate from the app language), text size, a reading place per Bible and local bookmarks in preferences. Home shows a local Bible tile first; `/bible`, `/bible/read`, `/bible/search` and `/bible/bookmarks` live in the Home tab, and the shell hides the bar on `/bible/read`. Reader: sticky one-row chapter bar with snap, verses with a number column, previous/next, quick jump, translation switch, Aa sizes 15/18/22, copy/share/save, search-target emphasis. Search: English through FTS5, Khmer (and any query FTS can't answer) by substring with zero-width spaces ignored; references like "John 3:16" or "យ៉ូហាន ៣:១៦" open the verse. Noto Serif and Noto Serif Khmer are bundled in `assets/google_fonts` (OFL, registered in the licence page). Tests: `bible_data_test.dart`, `bible_reader_test.dart`, one shell test in `app_back_test.dart`. Not verified on a device. Release APK grew from 26.1 to 37.0 MB (arm64).
- 2026-12-08, later: five tabs. The bar is Home, TV, Bible, Library, Favorite (ទំព័រដើម, ទូរទស្សន៍, ព្រះគម្ពីរបរិសុទ្ធ, បណ្ណាល័យ, ចូលចិត្ត), labels in the app's language. The Bible is its own shell branch (index 2, `/bible` and its read/search/bookmarks pages); Home's Bible tile switches to that tab with `go('/bible')`. Its button is a 58 dp rounded square (radius 20) standing `kNavBarRise` (14 dp) above the bar, the open-book-and-cross icon `assets/icons/app/nav_bible.svg` at 31 dp (others 22 dp): soft emerald with an emerald icon when closed, Deep Emerald (`Ct.chapterOn`) with a Warm Ivory icon and gold border when open; it scales to 0.94 under the finger (`Motion.micro`), and every tab change gives a selection-click haptic. The bar is `kNavBarRise` taller with a clear strip on top, so the whole button takes taps; the mini players sit above it. Bible screens speak the Bible's language, not the app's: `BibleLanguage` (in `bible_widgets.dart`) overrides the locale under the Bible home, reader, search and saved verses, keyed on the Bible on screen, and Bible sheets carry the language of the screen that opened them. Tests: five-tab order, centring, size, selection, Bible tab state and Back, Khmer labels on a 320 dp phone (`app_back_test.dart`); every app-language × Bible pair on the Bible home and reader with its sheet, search switching, a place per Bible (`bible_reader_test.dart`). 414 tests pass. Not verified on a device.
- 2026-12-08, later: the bar refined. Fixed "bottom overflowed by 2 px": the Bible column filled the bar's height exactly and its label's line height grew with the system text size; every piece now has a fixed height (`_Nav` in `ct_shell.dart`: label slot 16 dp that shrinks text to fit, 10 dp under labels), the Bible column is exactly `kNavBarRise` + `kNavBarHeight`. Plain tabs: 24 dp icon and label, muted, emerald when open (the soft pill is gone). Bible button: always Deep Emerald (#173D32, #2E6B57 on dark), 56 dp, radius 20, 30 dp icon; soft gold icon when closed, ivory icon in a 2 dp gold ring when open; label bolder than the others; press scale 0.94 over `Motion.touch`. Tests: no overflow at text sizes 1.0–2.0 on a 320×568 phone with a gesture bar, Khmer and English (the test reproduces the 2 px error when the column is 2 dp too tall). 418 tests pass. Not verified on a device.
- 2026-12-08, later: Home's video cards show the title only: one line, cut with an ellipsis (`softWrap: false`, so Khmer without spaces truncates too), 14 dp inside the card, with a faint text shadow. The description, duration pill and date or "time left" line are gone (`VideoCard.meta` removed); Continue watching keeps its progress bar. The shade now starts at 45% of the card's height (was 30%) and ends at 85% black, enough for white text. Blur, 16:9 picture, size, corners, snapping unchanged. Back history rechecked with five tabs; new test: the Home Bible tile switches to the Bible tab and Back returns Home, then to the background. Tests: `video_card_test.dart`. 423 tests pass. Not verified on a device.
- 2026-12-08, later: video cards sized by content. `VideoCard.heightFor(context, width)` is the 16:9 picture plus 8 dp, the title line (20), 5 dp, the metadata line (16) and 11 dp, both lines scaled with the system text size (240 wide: 195 dp, was 230); 12 dp side padding. Under the one-line title: a painted play triangle (no circle or background, 70% of the text size, same colour), 4 dp, then "24:35 · 8 Dec 2026" (`DateFormat('d MMM y')` in the app's language), one line, ellipsis; either part is left out when missing. The gradient's stops follow the picture's share of the card; the progress bar is 3 dp. All Home video rows use it. Tests: `video_card_test.dart` (content, glyph spacing, Khmer date, exact height, text x1.3 and x2 without overflow).
- 2026-12-08, later: fixed the red screen "Tried to modify a provider while the widget tree was building" on closing the Bible reader. The reader saved its place in `deactivate`, mid-rebuild, while the Bible home listened to that place; the failure then left the element tree inconsistent ('_elements.contains(element)' on every frame) and the delayed save timer measured a dead scroll view. Now the place is measured in `deactivate` and handed to `BibleResumeController.saveAfterBuild`, which stores it in preferences at once and updates the provider in a microtask (after the frame, only if the controller is still alive); the save timer is cancelled there and checks `mounted`. The TV player reset the immersive flag in `dispose` the same way: it now holds the controller from `initState` and resets it in a microtask, only if it set it. 429 tests pass. Test: closing the reader over the Bible home (`bible_reader_test.dart`).
- 2026-12-08, later: wording. The welcome screen greets without "Guest" (ភ្ញៀវ) when nobody is signed in (`preloaderGreeting*Plain`); the first onboarding page reads "ចម្រើនឡើងក្នុងព្រះបន្ទូល" over "ការអធិប្បាយ កិច្ចពិភាក្សាព្រះគម្ពីរ ចម្រៀង និងព្រះបន្ទូលប្រចាំថ្ងៃ។"; the Khmer tagline (`appTagline`) is "ស្វែងរកសេចក្តីពិត" (English unchanged). Seen on the emulator.
- 2026-12-08, later: Home settles on section headers (`lib/views/christian/widgets/section_snap.dart`). Each header is a `SectionSnapAnchor`; `SectionSnapPhysics` keeps the platform's own fling and only bends a fling that would stop within 80 dp (at most 12% of the viewport) of a header so it ends with that header at the top: a real fling keeps its own curve, stretched or shortened; a slow release settles on a critically damped spring. Fast flings cross sections freely; a touch stops the settling (it is an ordinary ballistic scroll); reduced motion turns it off; the list keeps its place under a `PageStorageKey`. The headers are measured when a fling starts, never during layout (the scroll view asks its physics during its own layout; a layout-time ask with nothing moving gets the plain fling, one mid-flight uses the last measurement). Carousels keep `CardSnapPhysics`. Tests: `section_snap_test.dart`. Emulator: a slow drag 40 px short of ប្រភេទ settled with it at the top; a fast fling crossed into the next section and stopped where its momentum ended; a second fling ended near សេចក្តីអធិប្បាយ and settled on it.
- 2026-12-08, later: the daily verse's Khmer text now comes from the Bible the app carries (KHM1954), looked up by the verse's English reference (`lib/data/bible/daily_verse_khmer.dart`, `dailyVerseKhmerProvider`): the verse card, the full-verse sheet and the shared text in Khmer show that text, a Khmer reference with Khmer digits, and the 1954 credit line; ranges ("Psalm 23:1-2") are joined. The server's Khmer (KSV 2005) and its credit stay as the fallback when the reference is not in KHM1954 (checked: all 365 references are), and English is unchanged. Tests: `daily_verse_khmer_test.dart` against the real bundled database. Seen on the emulator (Luke 1:37 with the 1954 credit).
- 2026-12-08, later: the sleep timer (`video_player_provider.dart`). When it runs out the video pauses, the player leaves full screen and steps down to the mini player (upright, system bars back), the screen is no longer kept on, so the phone darkens and locks after its own screen timeout, and the volume is put back to full for the next play. The last 8 seconds fade the volume down. "End of episode" does the same when the video ends instead of starting the next one. Cancelling the timer undoes a fade in progress. An app cannot lock the phone itself without device-administrator rights, so the system timeout does that. Tests: `sleep_timer_test.dart` (a fake YouTube controller behind `VideoPlayerController.newYoutubeController`; `webview_flutter_platform_interface` added as a dev dependency for the fake WebView platform). Emulator check (2026-12-08): a 10-minute timer ran out at 15:43; playback paused, the player dropped to the mini player and the keep-screen-on flag was released (0 windows holding it), so the phone's own screen timeout can turn the screen off and lock it.
- 2026-12-08, later: velocity-controlled carousel snapping (`CardSnapPhysics` in `common.dart`, same class, same call sites), then a fix for the regressions its first version caused (rows opening on their last cards; a flick running to the end of the row and never settling). Two root causes. (1) `PageStorage` files a scroll position under the `PageStorageKey`s above it and nothing else: once the Home list was keyed `home-sections` for section snapping, the vertical list and every horizontal row under it shared one saved offset, so a row built later came back at the page's (or another row's) offset, clamped to its end. Each row now has a key of its own (`row-<category slug>`, `row-continue`, `row-books`), which also gives it a position that survives scrolling away and back. (2) `BallisticScrollActivity.applyNewDimensions` restarts a flight from its current speed whenever the content extent changes, which a lazily built row does repeatedly as cards build; the first version worked the target out again from that speed on every restart, adding travel each time. The physics now remembers the card each scroll position is heading for (an `Expando` on the position) and a restart continues to it; a release (drag), a held finger let go (hold) or a jump (idle) starts a fresh target. Behaviour: dragging follows the finger; on release a short swipe (under 350 px/s) settles on the nearest card, a flick moves at least one card its way, travel grows with speed (`speed / 1,200` cards, at most 2 past the card the row is on; dragging itself is not limited), the row never rests between cards, and the ends of the row hold. The motion is one monotone cubic ease-out (`_CardSettleSimulation`) that leaves at the release speed and arrives at rest: no overshoot, bounce or speed jump; about 200 ms for a nudge, up to 400 ms for two cards. `carriedMomentum` is 0 (flicks don't stack); a touch stops the row where it is. Vertical scrolling and section snapping are untouched; the Bible chapter bar keeps the same ceiling with smaller buttons (`maxCards: 12, velocityPerCard: 250`). Tests: `card_snap_physics_test.dart`, 25: targets by speed, the two-card cap from a flush card and from part-way, row ends, one-card rows, no overshoot or reversal at any speed, release speed preserved, settle times, no stacking; and in a page of rows: every row starts at its first card after the page has scrolled, the unkeyed-row hazard (documents why the keys exist), positions of their own kept away and back, a row that grows or shrinks mid-flight still stops at its card (the restart keeps the target), a real fling lands flush within two cards of the drag, first and last cards hold, repeated zero-speed calls move nothing, a rebuild moves nothing, a touch stops the row, a page pushed and popped leaves the rows. 464 tests pass. Emulator (flutter_emulator, release arm64): all rows opened on their first items; on the sermon row from rest, a slow swipe (130 px in 600 ms) moved one card, a normal one (190 px in 200 ms) one card, a fast one (240 px in 100 ms) two cards; every row ended flush and stayed still for the rest of a 5-second recording; three fast swipes in a row moved two cards each; no Flutter errors in logcat. Limit: this emulator repaints only a few times a second under screen recording, so the settle time (200–400 ms by the unit tests) could not be measured on it; the Samsung phone was not connected.
- 2026-12-08, later: offline-first startup. Root cause: `ConnectionGate` covered the whole app with a blocking "No Internet Connection" page whenever the phone was offline, so a start without internet never got past it, although the Bible is entirely on the phone. Now `StartupFlow` (`lib/views/widgets/shared/startup_flow.dart`) plays the preloader, then shows the app, or the offline welcome (`OfflineWelcomeView`) if the phone is known to be offline; a connectivity check still running counts as online, so nothing waits on the network. Continue Offline opens `/bible` with the five-tab bar; Try Again rechecks (spinner, no double taps); the connection returning lets the app in by itself; a connection lost later never brings the welcome back. The blocking page is replaced by a dismissible `OfflineBanner` (Wi-Fi-off icon, "You're offline" / "Bible reading is still available.", ×) above the app that pushes content down; it comes back only after a reconnect and a new loss; "Back online" now uses the emerald palette. `LanguagePill` (globe, ខ្មែរ/English, chevron, menu) is on the offline welcome (top right) and the sign-up welcome; it saves the locale through `localeProvider` (Khmer on first launch, restored afterwards) and does not touch the Bible translation. Approved strings added to both ARB files as given. Kantumruy Pro 400–700 is now bundled in `assets/google_fonts` (it was downloaded at runtime, so a first start offline had no app font). `ApiClient` requests time out after 20 s (uploads 90 s), so Wi-Fi without internet ends in a page's offline state rather than an endless spinner. `AsyncBody` shows a friendly offline message when it has nothing to show offline, and retries once an error that predates the latest reconnect (`reconnectsProvider`); on reconnect the gate also refreshes Home, the library and announcements if they hold an error (`refreshAfterReconnect`). Internet vs server failure: the connectivity check counts any public host as online, so a down server shows the pages' "Couldn't load" message, not "offline". Tests: `startup_flow_test.dart` (8), `offline_welcome_view_test.dart` (9: exact strings and order in both languages, first-launch Khmer, pill switching and saving, buttons, small phone with large text, dark), `connection_gate_test.dart` rewritten for the banner (11). 477 tests pass. Emulator (airplane mode, clean install): first launch showed the Khmer offline welcome with the bundled font; Try Again kept it; the pill switched to English instantly and English survived a restart; Continue Offline opened the Bible with the banner; Genesis 1 read offline; turning airplane mode off removed the banner while the reader stayed on Genesis 1. That run found Home not recovering after reconnecting (its data failed during the preloader, off screen), fixed by the reconnect refresh above; the fix and the remaining scenarios (Wi-Fi without internet, server down, dark mode) are left to the user's testing, as asked.
- Books already in the `sabbath_school_books` table become lessons (default collection) with their year and quarter kept; nothing is deleted or re-ordered.
- The `/live/:id` route is kept for links; the TV page no longer uses it.
