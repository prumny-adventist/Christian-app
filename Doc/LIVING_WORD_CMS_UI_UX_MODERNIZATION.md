# Living Word CMS: UI/UX Modernization and Brand Identity

Act as a senior UI/UX designer, brand identity specialist, design system architect, frontend developer, and enterprise CMS usability expert.

Modernize the existing Laravel CMS admin panel in `christian_back_end` to establish a premium, professional, lightweight, and visually consistent administration interface for Living Word.

Reference platforms, in priority order:

1. Linear: simplicity, speed, typography, and information density.
2. Stripe Dashboard: professional data presentation, tables, forms, and administrative workflows.
3. Notion: clean navigation, usability, and visual consistency.

Use these platforms as UX references only. Living Word's approved brand identity takes precedence over their visual identities.

## 1. Mandatory reference documents

Before implementation, read and understand:

- `CLAUDE.md`
- `LIVING_WORD_IMPLEMENTATION.md`
- `LIVING_WORD_BIBLE_IMPLEMENTATION.md`

Locate these documents in the repository if their paths differ. Inspect the existing mobile application's brand assets, design tokens, typography, color system, themes, and shared components, particularly:

- `christian_front_end/assets/images/brand/`
- `Ct`
- `CtPalette`
- `AppColors`
- `buildAppTheme`

Use these references to understand Living Word's established visual identity. They provide branding and design guidance for this task only. Do not reimplement mobile application features or execute unrelated functional requirements from those documents. This specification controls the scope of CMS modernization.

## 2. Strict implementation constraints

This task is strictly a UI/UX modernization and visual rebranding project. The existing CMS logic, processes, functionality, and workflows are already satisfactory.

**DO NOT modify:**

- Business logic or algorithms.
- Backend architecture.
- Database structure, schemas, migrations, or existing data.
- API endpoints, request parameters, or response structures.
- Controllers or service logic.
- Authentication and authorization mechanisms.
- User roles and permissions.
- Existing administrative workflows and processes.
- Content publishing logic.
- Search, filtering, sorting, and pagination logic.
- Existing routes and navigation destinations.
- Form submission and validation logic.
- Third-party integrations.
- Existing functional features.
- Mobile application functionality.
- Bible database, Scripture content, or reader functionality.

Restrict implementation to the CMS presentation layer, including templates, stylesheets, visual components, local brand assets, icons, and presentation-only interactions. Preserve all existing functionality exactly as before. Reuse existing components, dependencies, state management, and frontend architecture wherever possible. Do not rebuild the application from scratch.

If a visual improvement requires a functional change, stop that specific change and report it for approval. Do not deploy without authorization.

## 3. Living Word brand identity

Replace obsolete AMS E-Radio visual branding throughout the CMS with Living Word's approved branding.

| Element | Approved value |
| --- | --- |
| English name | Living Word |
| Khmer name | ព្រះបន្ទូលរស់ |
| English tagline | Discover Truth. Grow in Faith. |
| Khmer tagline | ស្វែងរកសេចក្តីពិត និងរីកចម្រើនក្នុងជំនឿ |
| Positioning | Independent, Christ-centered, Scripture-based Christian digital ministry |
| Personality | Peaceful, loving, trustworthy, welcoming, inspiring, professional |
| Style | Minimalist, modern, elegant, timeless, lightweight, content-first |

The CMS must visually belong to the same product ecosystem as the Living Word mobile application while maintaining professional administrative usability. Do not imply official church affiliation.

## 4. Logo and brand asset replacement

Locate and reuse the original approved Living Word assets:

- `living-word-app-icon.svg`
- `living-word-app-icon.png`
- `living-word-alternative-icon.svg`
- `living-word-alternative-icon.png`

Inspect `christian_front_end/assets/images/brand/` and other existing asset directories to identify the correct files.

- Replace the existing AMS E-Radio logo with the approved Living Word logo.
- Replace generic CMS branding with Living Word CMS branding where appropriate.
- Update sidebar branding and workspace identity.
- Update login and authentication page branding.
- Update browser favicon and browser tab title.
- Update existing loading-screen branding, where applicable.
- Update other obsolete E-Radio visual branding throughout CMS templates.
- Prefer SVG for crisp rendering and lightweight performance.
- Use the approved inverse logo where necessary for contrast.

Do not modify the original logo geometry, proportions, colors, or artwork. Do not invent a replacement logo or use unrelated Christian imagery. If the approved assets are missing, report their expected paths instead of generating substitutes. Continue independent UI work where possible.

Do not change internal application identifiers, Docker project names, package names, environment configuration, or backend service identifiers merely to update branding. Use presentation-layer branding instead of changing `APP_NAME` or other shared runtime configuration.

## 5. Approved color system

Replace the existing pink/red brand accent system and unrelated legacy colors with Living Word's approved design tokens.

### Primary brand colors

| Token | Color |
| --- | --- |
| Deep Emerald | `#173D32` |
| Warm Ivory | `#F5E8CD` |

### Light mode

| Token | Color |
| --- | --- |
| Main background | `#FAF7F0` |
| Surface | `#FFFFFF` |
| Primary text | `#173D32` |
| Secondary text | `#63736B` |
| Border | `#E2DED3` |

### Dark mode

| Token | Color |
| --- | --- |
| Main background | `#101D18` |
| Surface | `#1C3028` |
| Primary text | `#F5E8CD` |
| Secondary text | `#A9B8AF` |

### Color application

- Use Deep Emerald for primary buttons, brand elements, selected states, and important headings.
- Use Warm Ivory for secondary highlights and contrasting elements on emerald backgrounds.
- Use neutral backgrounds and white surfaces to improve readability in light mode.
- Use subtle borders and restrained elevation.
- Define accessible hover, pressed, focus, selected, and disabled states.
- Retain conventional semantic colors for success, warning, error, destructive actions, and information.
- Do not replace functional error indicators or destructive actions with brand green.
- Ensure WCAG AA contrast wherever applicable. Avoid emerald text on dark surfaces where contrast is insufficient.
- Avoid excessive emerald backgrounds across large data tables and forms.

Centralize all visual tokens in the existing CSS or theme architecture. Avoid hardcoded colors across individual pages. Support existing light and dark themes if available. Do not introduce new theme settings or persistence logic without approval.

## 6. Sidebar navigation

- Use Deep Emerald as the primary sidebar background.
- Display the approved Living Word logo and product name at the top.
- Keep branding fixed while the navigation area scrolls independently.
- Use Warm Ivory or accessible contrasting colors for selected navigation items.
- Use muted, readable colors for inactive items.
- Improve icon consistency, spacing, and section grouping.
- Use a subtle scrollbar instead of the visually intrusive default scrollbar.
- Provide a collapsible sidebar with an icon-only presentation mode.
- Display accessible tooltips when collapsed.
- Preserve all existing navigation destinations and permissions.
- Do not remove existing modules.

The sidebar should feel compact, professional, and easy to scan.

## 7. Header and page layout

- Modernize the top navigation bar.
- Improve breadcrumb styling and alignment.
- Optimize page title hierarchy and descriptions.
- Standardize primary action button placement.
- Reduce unnecessary header height and whitespace.
- Make better use of available desktop screen width.
- Maintain consistent content margins across pages.
- Improve administrator profile and notification button styling.
- Preserve all existing header functionality.

## 8. Administrative data tables

Modernize all existing data tables with productivity as the priority.

- Improve information density and row spacing.
- Standardize table headers and column alignment.
- Improve typography hierarchy.
- Improve thumbnail and placeholder presentation.
- Add subtle row hover feedback.
- Refine status badges.
- Standardize date and time presentation without changing underlying values.
- Improve sorting indicators without changing sorting logic.
- Modernize pagination controls without changing pagination behavior.
- Improve Edit, Delete, View, and other existing action buttons.
- Clearly distinguish destructive actions.
- Handle long Khmer and English titles gracefully.
- Avoid unnecessary horizontal scrolling.
- Preserve all existing table columns, data, and actions.

Use compact but comfortable row heights, rather than oversized cards or excessive spacing.

## 9. Search and filters

- Improve the arrangement of existing search fields, dropdowns, and filters.
- Standardize input heights, icons, borders, and typography.
- Optimize spacing and alignment.
- Improve hover, focus, selected, and disabled states.
- Allow controls to adapt to available screen width.
- Keep the interface compact and easy to understand.

Do not modify underlying search, filtering, or sorting behavior.

## 10. Forms and dialogs

Modernize existing text fields, dropdowns, checkboxes, radio buttons, toggles, date pickers, file upload components, content editing forms, confirmation dialogs, and modals.

- Establish consistent spacing and field grouping.
- Improve label hierarchy and required-field indicators.
- Improve existing validation message presentation.
- Clearly distinguish primary, secondary, and destructive actions.
- Refine existing loading, empty, success, and error states.
- Preserve all existing form fields, validation rules, submission behavior, and workflows.

## 11. Typography and localization

The current Living Word mobile implementation uses Kantumruy Pro. The approved specification also suggests Inter for English and Noto Sans Khmer for Khmer interfaces.

- Evaluate the existing available font assets first.
- Prefer consistency with the existing Living Word mobile typography.
- Ensure excellent readability for data-intensive administrative screens.
- Support Khmer and English Unicode text correctly.
- Ensure correct Khmer character shaping and subscript rendering.
- Standardize heading sizes, labels, descriptions, table content, and metadata.
- Use appropriate line heights for Khmer.
- Prevent text clipping and unintended truncation.
- Avoid unnecessary font files and excessive font weights.

Preserve existing language settings and translation logic. Do not introduce unrelated language functionality.

## 12. UI terminology consistency

Audit visible CMS labels against the approved Living Word terminology in `LIVING_WORD_IMPLEMENTATION.md`. Correct obsolete presentation labels where their meaning and existing functionality are unambiguous.

Examples:

| Existing visible label | Proposed visible label |
| --- | --- |
| AMS E-Radio | Living Word |
| Podcasts | Video Series, where the existing module manages video series |
| New Podcast Program | New Video Series, where appropriate |
| Podcast Category | Video Category, where appropriate |

Apply consistent terminology across sidebar labels, breadcrumbs, page titles, buttons, placeholders, forms, and dialogs. Use approved category terminology from the reference specification.

Do not rename database tables, model classes, internal identifiers, API endpoints, routes, or category slugs. If a terminology change could alter the meaning of an existing feature, report it rather than guessing.

Preserve existing Radio Channels and Radio Studio functionality unless separately instructed to remove them. The mobile app's TV-only requirement does not authorize removing CMS radio modules.

## 13. Motion and microinteractions

Implement subtle, lightweight interaction feedback inspired by Linear and Stripe Dashboard.

| Interaction | Recommended duration |
| --- | --- |
| Button feedback | 80–120 ms |
| Hover transition | 100–150 ms |
| Microinteractions | 100–180 ms |
| Dropdown transition | 150–200 ms |
| Sidebar expansion/collapse | 200–250 ms |
| Modal transition | 200–250 ms |

- Use lightweight CSS transitions.
- Ensure interactions remain immediately responsive.
- Respect reduced-motion preferences.
- Avoid decorative animations.
- Avoid excessive scaling, bouncing, blur, glow, and heavy shadows.
- Avoid animations that interfere with administrative workflows.
- Do not introduce artificial loading delays.

## 14. Responsive design and accessibility

Optimize the CMS for standard desktop monitors, large desktop monitors, ultrawide monitors, laptops, and tablets.

Ensure:

- Efficient use of available screen space.
- Responsive tables and forms.
- Proper sidebar behavior.
- Consistent content alignment.
- No unintended layout overflow or overlapping elements.
- Readable Khmer and English text.
- Accessible keyboard navigation and visible focus indicators.
- Correct rendering at different browser zoom levels.
- Accessible contrast and interaction states.

## 15. Centralized design system

Establish or refine a reusable CMS design system aligned with Living Word's existing mobile identity.

Centralize brand colors, semantic colors, typography, spacing, corner radii, borders, shadows, component dimensions, icons, interaction states, and animation durations.

Use shared styles and reusable visual components across all CMS modules. Do not introduce inconsistent page-specific styling or a second competing brand identity.

## 16. Apply the design across all CMS modules

Do not modernize only the Video Series page. Apply the visual system consistently across all existing administrative modules, including:

- Dashboard.
- Daily Bible Verse.
- Video Series.
- Videos.
- Christian Library.
- Youth & Evangelism.
- Radio Channels.
- Radio Studio, where it shares the CMS presentation layer.
- Categories.
- Tags.
- Artists.
- Admin Users.
- Customers.
- Roles.
- Settings.
- Authentication pages.
- Other existing CMS pages.

Preserve each module's existing functionality, permissions, and workflows. If a listed module does not exist, do not create it merely to satisfy this visual modernization specification.

## 17. Performance requirements

- Keep the CMS lightweight and responsive.
- Avoid unnecessary dependencies.
- Reuse the existing frontend framework and architecture.
- Prefer optimized SVG icons and brand assets.
- Avoid additional API requests.
- Avoid unnecessary JavaScript execution.
- Minimize unnecessary rendering and layout work.
- Preserve or improve existing frontend performance.

Do not sacrifice responsiveness for visual effects.

## 18. Implementation process

1. Read the supplied reference documents.
2. Inspect the existing CMS frontend and mobile application branding.
3. Identify the approved logo assets and exact design tokens.
4. Capture baseline screenshots and existing functional behavior.
5. Audit the CMS for outdated branding and visual inconsistencies.
6. Establish the centralized CMS design system.
7. Replace obsolete visual branding.
8. Modernize the sidebar, header, and shared layouts.
9. Modernize tables, filters, forms, buttons, and dialogs.
10. Apply the visual system consistently across all existing modules.
11. Perform browser-based visual and functional regression testing.
12. Compare before-and-after screenshots.
13. Review the complete code diff to ensure no business logic or backend functionality has changed.

Work in small, coherent, testable phases. Do not revert unrelated existing changes. Implement the work, not just a design proposal.

## 19. Testing and validation

Test the actual CMS in a browser rather than relying solely on source-code inspection. Use available browser automation or developer tools and run applicable existing tests, lint checks, and builds.

Verify:

- Correct Living Word logo, name, and visual identity.
- Exact approved brand colors.
- Consistent branding across all CMS modules.
- Correct desktop, laptop, ultrawide, and tablet layouts.
- Sidebar scrolling and collapse behavior.
- Existing navigation and permissions.
- Existing search, filtering, sorting, and pagination.
- Existing forms and validation.
- Existing content-management and publishing workflows.
- Correct Khmer and English rendering.
- Accessible focus and interaction states.
- No JavaScript errors or layout overflow.
- No new functional regressions.

Use a safe development or test environment. Do not modify live content, delete production records, or deploy without authorization. Record pre-existing failures separately and do not suppress tests to obtain a pass.

The Android emulator testing protocol in `CLAUDE.md` applies to mobile changes, which are outside this task's scope. Do not modify or rebuild the mobile application merely to test the CMS. If browser testing is unavailable, report the limitation rather than claiming successful visual verification.

## 20. Acceptance criteria

Status as verified on 2026-12-08 in a local preview of the CMS (Chrome via Playwright, SQLite copy with sample data; the live stack was not touched and nothing was deployed). Details in section 22.

- [x] The CMS has a modern, professional, visually consistent design. All 33 CMS pages and the sign-in pages were screenshotted before and after at 1440 px, and six key pages at 768–2560 px.
- [x] Obsolete AMS E-Radio visual identity is replaced with Living Word: sidebar, sign-in pages, browser tab title, favicon, footer and breadcrumbs. Exception, for approval: the customer password-reset email (`resources/views/emails/password-reset-code.blade.php`) still says E-Radio.
- [x] The original approved Living Word logo is used correctly: the files are byte-identical copies, unmodified. The repository names them `living_word_icon.svg/.png` (primary), `living_word_icon_alt.svg` (inverse) and `living_word_symbol.svg`; there is no inverse PNG.
- [x] The approved brand color system is implemented consistently, from one token set in `resources/css/app.css`. All text pairs meet WCAG AA (lowest: secondary text on the page background, 4.68:1).
- [x] The administrative interface is compact, readable, and efficient: 36 px controls, 10 px table cell padding, collapsible sidebar, no page-level horizontal overflow at any tested size.
- [x] All existing administrative workflows remain unchanged: 30 browser checks pass (sign-in, menus, search, filters, sorting, paging, create / validate / edit / delete, keyboard focus, sign-out), with no JavaScript errors.
- [x] All existing functional features continue working correctly: the PHPUnit suite fails exactly the tests it failed before the change (pre-existing failures from the earlier taxonomy migration and missing image tools); none new.
- [x] No backend, database, API, algorithm, or business logic changes are introduced: only Blade templates, CSS, the sidebar part of `resources/js/app.js`, `lang/km.json` and new brand images changed; 9 feature tests were updated where they asserted the old markup or wording.
- [x] No unnecessary dependencies are introduced (none added to composer.json or package.json).
- [ ] Performance remains equal to or better than the existing implementation. Partly: CSS is smaller (22.6 KB vs 24.8 KB gzipped, after removing unused radio-studio styles), pages transfer 15–19% less and first paint is unchanged; but the load event is 35–70 ms later on the admin pages and the sign-in page downloads about 40 KB more, because Khmer text now loads the Khmer part of Kantumruy Pro instead of a system font.

## 21. Final report

Provide:

- Summary of visual improvements and branding changes.
- Design system and color tokens implemented.
- Modified files and components.
- Before-and-after screenshots.
- Browser testing results.
- Regression testing results.
- Known limitations and unresolved issues.
- Confirmation based on the reviewed code diff that existing business logic, algorithms, database, APIs, and workflows remain unchanged.

Distinguish actual verified results from untested behavior. If any requested UI improvement requires changing business logic or existing workflows, stop that specific change and report it for approval.

The final result should feel like a premium Living Word CMS that combines Linear's efficiency, Stripe Dashboard's professionalism, and Living Word's established visual identity.

**Redesign the presentation layer, not the application.**

## 22. Implementation record (2026-12-08)

**Approach.** One token set (`:root` in `resources/css/app.css`) and one shared component layer at the end of the same file; legacy token names (`--pink`, `--violet`, …) are aliases of the new ones. Destructive actions, validation messages and the notification dot use the danger token, never brand green. The CMS has no dark theme, so none was added.

**Tokens.** Deep Emerald `#173D32`, Warm Ivory `#F5E8CD`, gold `#C9A24A`; background `#FAF7F0`, surface `#FFFFFF`, primary text `#173D32`, secondary text `#63736B`, border `#E2DED3`; success `#1D7044`, warning `#8A5A00`, danger `#B42318`, info `#1D5C94`, each with a soft background; radii 6 / 8 / 12 px; controls 36 / 30 px; motion 100 ms (press), 130 ms (hover), 160 ms (micro), 180 ms (menus), 220 ms (sidebar); reduced motion honoured.

**Changed files.** `resources/css/app.css`, `resources/js/app.js` (sidebar collapse and its tooltips only), `lang/km.json` (63 added keys, none changed), `public/images/brand/*` (copies of the approved icons), `src/CmsAdmin/Views/partials/brand-head.blade.php` (new), and these templates: `layout`, `partials/{sidebar,locale-head,filtered-table,tag-tree}`, `auth/{layout,login,register}`, `dashboard`, `categories/{index,create}`, `programs/{index,create,edit,_form}`, `media-contents/{index,create,edit,_form}`, `music/index`, `radio-channels/index`, `sabbath-school/edit`, `UserManagement/Views/roles/_form`. Tests updated: `CatalogManagementTest`, `CmsDashboardTest`, `CmsMusicAdminTest`, `CmsPodcastAdminTest`, `CmsTaxonomyLabelTest`, `LanguageSettingTest`, `RadioStudioSettingTest`, `UserManagementTest`.

**Terminology.** Podcast / episode / show became Video Series / video / series on the series and video screens, the dashboard and the category list; the Videos page title, its "New" menu and the dashboard cards use the approved category names. Database names, slugs, routes and controller constants were not renamed; where a controller supplies an old label (Videos tabs, the role matrix), the view shows the approved name instead.

**Before-and-after screenshots.** `Doc/cms-screenshots/*-before-after.png` (sign-in, dashboard, video series, videos, video edit, categories, settings, customers).

**Not changed, for approval.**

1. The customer password-reset email still carries E-Radio text and the old logo: it is sent to app users, outside the CMS.
2. Delete confirmations use the browser's own confirm box, which cannot be styled; a custom dialog would change the interaction.
3. Messages written in controllers still use the old words ("Podcast created. Add its first episode below.", "Podcast updated.", "Podcast deleted.", "Category deleted, along with its podcasts and media content."); controllers are out of scope.
4. To bring load time back to the baseline: self-host Kantumruy Pro, or load only its Latin subset and keep a system Khmer font.
5. Several older English strings had no Khmer translation before this work and still have none (for example the Categories page description).


**Radio hidden (2026-12-08, later).** Every feature labelled radio is hidden from the panel: the Radio Channels and Radio Studio menu items; the dashboard's Sync radio channels button, Radio channels and Radio-browser sync cards, and Recent radio channels and Channel status panels; the Radio Scraper and Radio Studio settings tabs (Settings now opens on Storage); radio permissions on the Permissions page; and the Radio Channels row on the role form. That row and its checkboxes stay in the form, so saving a role keeps radio permissions as they are. The TV category's content type reads "Live TV" instead of "Live TV & Radio"; its slug `tv-radio` is data and is unchanged. Nothing was removed: routes, permissions, data and the radio pages remain, reachable by address. One switch brings it all back: `config('cms-admin.show_radio')` (unset, so off). Tests: the radio tests run with the switch on; `RadioStudioSettingTest::test_radio_is_hidden_from_the_panel_by_default` covers the default.

**Customers and artists hidden (2026-12-08, later).** Same approach as radio, with one switch each, both unset and so off: `config('cms-admin.show_customers')` and `config('cms-admin.show_artists')`. Customers: no sidebar item, no Customers link on the dashboard's Users online panel, people using the app are labelled "app users", and the Customers permissions are hidden on the Permissions page and the role form. Artists: no sidebar item; the Artist card on the video form is hidden but stays in the form, so saving keeps an item's artists; no artist names under titles on Videos, Media Content and series pages, nor "Unknown artist" on the dashboard; and the Artists permissions are hidden. The Videos page's Region filter still reads artists' regions (filtering logic). Pages, routes, permissions and data remain. Full removal of artists (code and stored links) was not done: it is destructive and needs approval. Test: `UserManagementTest::test_customers_and_artists_are_hidden_from_the_panel_by_default`.

**Dashboard reports (2026-12-08, later).** Checked against the live database (read-only): no user had a country (Tailscale Funnel adds no country header) and no app user had ever signed in with a token, so "Visitors by country", "Users online", "All users online" and the top bar's online count showed nothing real. They were removed, with the country map script (`resources/js/dashboard-map.js`) and `App\Support\OnlineUsers`. Play counts are real (the app's player calls `POST /api/media-contents/{id}/play`), so the dashboard now reports the top 5 categories by plays and the top 20 most played items, with a "Total plays" card beside "All users". The `RecordUserCountry` API middleware is left in place (it changes nothing the app sees). Tests: `CmsDashboardTest::test_the_play_reports_*`; the tests of the removed panels were deleted. Not deployed.
