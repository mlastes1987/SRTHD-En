# Changelog

This changelog covers packaged translation previews and public tooling.
Earlier work is recorded under the first packaged preview and the development
history below.

The first public release is **0.89** for **PS3 NPJB00514** and **Vita PCSG00260**.
[Download the patches](https://github.com/mlastes1987/SRTHD-En/releases/tag/v0.89).

## Version 0.89 — 2026-12-09

- Standardized **New Super Alloy Z** in both Great Mazinger quotes and revised
  Zeong's line about mistakes made in youth, based on reports from **scoutsception**.
- Fixed the order of native format arguments in six battle-log messages.
- Translated the Vita **Upload**, **Download**, **Destroyed Units**, and
  **Spirit Command Target** banners. Centered both network headings and hid
  the borrowed suffix on the Download banner.
- Audited both builds for missing text, measured menu and battle-dialogue
  widths, and inspected the packed UI atlases. More PS3 playtesting and
  Vita hardware verification are pending.
- Published the PS3 installer and the Vita rePatch generator as patch files
  for use with a matching copy of the game. Both title screens read
  `pk87` / `eng v0.89`.

## PS3 0.1.20-preview / Vita 0.1.21-vita-preview — 2026-12-07

- Renamed **Solid Weapon +** to **Shell Weapon +** in the upgrade item list
  and pickup message.
- Renamed the intermission option **Unit leaves** to **Remove Unit**.
- Checked text widths on both platforms and verified the local RPCS3 and
  Vita3K installs against their package manifests.

## PS3 0.1.19-preview / Vita 0.1.20-vita-preview — 2026-12-04

- Added the English **Select Team Members** banner to the team assembly
  screen and put “Choose your team members.” on one line.
- Standardized **Zeta Gundam** and **Pikadron** across unit labels, dialogue,
  and mission text. Renamed **Wave Rider Assault** to **Waverider Crash**.
- Shortened the intermission progress format to fit longer counts.
  The reported Episode 10 example now reads **Ep.10 <150 turns>**.
- Both packages passed headless checks, and the local RPCS3 and Vita3K
  installs matched their manifests. In-game alignment still needs checking.

## PS3 0.1.18-preview / Vita 0.1.19-vita-preview — 2026-12-04

- Fit the stage-clear save confirmation onto two native rows.
- Removed the extra line breaks from the Part 2 unlock notice and related
  save, cancellation, and bonus messages. Verified all 22 updated strings
  in the PS3 and Vita builds.

## PS3 0.1.17-preview / Vita 0.1.18-vita-preview — 2026-12-03

- Completed the English story, battle, and second persuasion passes.
  The cumulative edits cover 242 narration, mission card, and ending
  entries, 3,881 battle and persuasion entries, and 11 player prompts.
  Verified all 1,340 persuasion lines across 53 blocks against both
  platforms' narrower text box. All 4,979 battle quote rows fit a single
  two-row page in the source audit.
- Rewrapped the reported Gundam F91 persuasion quote, revised Getter
  Poseidon's hit reaction to “Heh! Barely felt it!”, and removed the extra
  carriage return from the Photon Engine pickup message.
- Added the English **Select Weapon** banner to the shared PS3 and Vita UI
  tools. Changed **Remote Weapon +**, its effect text, and the pickup message
  to **Ranged**. Shortened the cramped **Terrain** label to **Terr**.
- Verified 6,898 PS3 translation rows and 6,711 Vita text occurrences.
  The Vita check verified 291 relocated strings and 26 runtime hooks.
  Both ZIPs passed package checks, and both local emulator installs matched
  the new manifests. The dialogue and UI changes still need in-game testing.

## PS3 0.1.16-preview / Vita 0.1.17-vita-preview — 2026-12-03

- Completed a first editing pass on the story, revising 235 rows across the
  opening narration, mission briefings and previews, and both endings.
- Revised 1,801 battle and persuasion lines for more natural English.
  This includes Mazinger and Getter units and the Gundam unit blocks from
  Z Gundam through Nu Gundam. Unit dialogue review continues.
- Checked every revised line against its screen and buffer limits. The
  edited battle and persuasion lines each fit a single two-row page.
  The full quote audit found 13 entries that still use two pages.
- Verified all 6,898 PS3 translation rows and 6,711 Vita string occurrences.
  Both packages passed their headless checks. The revised scenes are ready
  for in-game playtesting.

## PS3 0.1.15-preview / Vita 0.1.16-vita-preview — 2026-12-03

- Shortened the unacquired Upgrade Item row from 20 dashes to three.
  Acquired items still display their name and quantity, including zero.
  Both build tools now check the placeholder's width.
- Restored the battle line **“This Nu Gundam isn't just for show!”**

## PS3 0.1.14-preview / Vita 0.1.15-vita-preview — 2026-12-02

- Changed the enemy reinforcement notice to one line so it fits the
  centered map popup.
- Fit four Hyaku Shiki persuasion quotes into two rows. The quote audit
  checks the shorter width budget for those lines and the two earlier
  Zssa fixes.
- Standardized **Battle Beast** and **Mechasaur** across the shared battle
  dialogue.

## PS3 0.1.13-preview / Vita 0.1.14-vita-preview — 2026-12-02

- Translated all 12 persistent spirit indicators in display order.
  **Va** (Valor), **Fl** (Flash), **Ir** (Iron), **Fo** (Focus), **Su** (Sure),
  **Ac** (Accel), **Ru** (Rush), **Sn** (Snipe), **Wa** (Wake), **Me** (Mercy),
  **Re** (Reason), and **Ja** (Jam).
- Gave the dim and highlighted layers the same fixed spacing in Unit Stats
  and the battle forecast, preserving the game's effect flags. Other text
  continues to use proportional spacing.
- Shortened weapon categories to **Melee**, **Beam**, **Shell**, **Ranged**,
  and **Special**. Corrected both appearances of **Alpa** in Alpha Azieru's
  battle dialogue and changed the water and space terrain indicators to
  **W** and **S**.
- Checked the PS3 executable's updated literals and call sites and tested
  the Vita indicator wrapper and advance routines in Unicorn. The updated
  screens still need an in-game visual pass.

## PS3 0.1.12-preview / Vita 0.1.13-vita-preview — 2026-11-30

- Removed excess padding from the terrain tag so **Mountain** fits its
  text buffer without spilling into the next modifier. The alternate
  base-tile display now uses **HQ**.
- Translated the **Spirit Commands** headings on the command panel and
  Unit Stats screen. These sprites use a different atlas from the
  intermission headings.
- Shortened the Screen Zoom endpoints to **Out** and **In** to clear the
  zoom arrows.
- Rephrased two Zssa persuasion quotes to fit one page each. The quote
  audit preserves their two rows and checks their width against the
  smaller persuasion text area.

## PS3 0.1.11-preview / Vita 0.1.12-vita-preview — 2026-11-23

- Restored Dom's full **Giant Bazooka** name and shortened the item label
  **Photon Power Engine** to **Photon Engine** to clear the quantity column.
  The pickup message uses the same item name.
- Renamed the Hero spirit commands **Reson.** and **Blaze** to **Reason** and
  **Valor**, including the corresponding combat diagnostics.
- Kept the withdrawal confirmation's warning and reward in independent
  centered rows. The reward still displays the actual item name.
- Translated **Unit List**, **Withdraw Unit**, **Spirit Commands**,
  **Free Spirit Commands**, and **Enemy Roster**. Unit List has its own atlas
  region and draw pane, keeping it independent of the Withdraw sprite.
- Gave **Deploy**, **Confirm**, and **Back** individual Vita coordinates
  beside their button icons. A headless ARM test checks each label and origin.
- Rebuilt and verified both playtest packages. The layout changes still
  need in-game confirmation.

## PS3 0.1.10-preview / Vita 0.1.11-vita-preview — 2026-11-22

- Fit the eight intermission help descriptions on one row each and checked
  all 50 item-effect rows against the native text fields.
- Kept Aiming Corrector's hit bonus above the confirmation's target-unit row.
  Haro uses a short item preview and lists all seven stat increases across
  the confirmation's two native rows.
- Translated the **Upgrade Unit** and **Upgrade Item** banners on both
  platforms, preserving the rest of the menu atlas.
- Right-aligned **(End)** inside the map-clear preview on both platforms.
- Published the build tools for these changes and the preceding playtest
  fixes, including Vita dialogue row handling, deployment hints, Quick
  Command labels, and weapon-list marker placement. Builds use the updated
  maintainer translation CSV for the shared text.
- Rebuilt both packages. The PS3 installer integration tests and all 32 Vita
  tests passed, and both emulator installs matched their release manifests.
  The changed screens still need an in-game visual pass.

## PS3 0.1.9-preview / Vita 0.1.10-vita-preview — 2026-11-20

### Both platforms

- Translated the Situation menu banner as **Battle Report** and fit the entire
  **Level Up!** graphic, including the exclamation mark, into one native sprite tile.
- Shortened terrain labels to fit their display fields. The revised names include
  **Blocked**, **HQ**, **Tower**, and **Asteroid**.
- Condensed the early End Phase warning to a single row while keeping the
  number of units that can still act.

### Vita

- Fixed the prebattle deployment and repositioning prompts. The English
  instructions and Confirm, Back, and Deploy hints now use the encoding
  expected by that screen's text renderer.
- Placed the post-movement **P** marker in a dedicated column before Power
  in both weapon lists, clear of the weapon names.
- Shortened **Search**, **Roster**, **Save**, and **Spirits** in Quick Command.
- Restored the map modifier format that displays a single percent sign.
- Split battle and persuasion dialogue into individual UTF-8 rows before
  rendering. This removes the extra conversion through the 96-byte row
  buffers that could repeat the next line or cut off a word. Two-page
  attack timing remains in place.

### Validation

- Headless Vita checks passed for the reported dialogue examples, page
  transitions, and 4,904 matched quote occurrences, including 28 with two
  pages. All 32 Vita tests passed. The archive check verified eight
  replacements and 154 identical untouched entries.
- The PS3 build verified 6,898 translated entries and passed installer
  integration checks for installation, upgrade, rollback, and restoration.
- Both ZIPs passed integrity and checksum checks. The maintainer's RPCS3
  and Vita3K installs were updated and matched the release manifests.
- In-game confirmation is still needed for the latest Vita layout and
  dialogue changes, including multi-unit attacks and fast-forward.
  Vita hardware rePatch compatibility remains unverified.

## PS3 0.1.8-preview / Vita 0.1.9-vita-preview — 2026-11-16

- Restored the original Japanese glyphs for the gray battle forecast
  indicators, replacing the concatenated Latin placeholders while the
  indicator labels await a reviewed English treatment.
- Rebuilt both packages with the matching title-screen version labels.

## PS3 0.1.7-preview / Vita 0.1.8-vita-preview — 2026-11-16

- Corrected the unit names **Rhine X1**, **Bado**, and **Zuu** in the
  shared English text.
- Relettered the status tabs, including **Weapon Stats**, to fit their
  individual labels and avoid overlap.
- Added the existing **Ally Roster** translation to the Vita menu atlas.
- Rebuilt the PS3 installer and Vita rePatch ZIP for the screenshot fixes.

## PS3 0.1.5-preview / Vita 0.1.6-vita-preview — 2026-11-09

- Repositioned the MAP strip labels and percentages so the full words
  **Evade** and **Recover** fit at the original font size. Measured gaps
  are at least 14 pixels for values up to ±100% in the 1280-pixel layout.
- Translated all 17 PS3 terrain names, including **Plains** next to MAP.
  Added **Pond** and **Lake** to complete the Vita terrain table.
- Shortened the overflowing Upgrade Item placeholder to three dashes.
- Fixed the team selection prompt so “Choose 6 units you like” and
  “as your team members.” sit on separate rows. The displayed count
  still comes from the game.
- Verified both build packages. The revised layouts await an in-game check.

## PS3 0.1.2-preview / Vita 0.1.3-vita-preview — 2026-11-05

- Added a small white two-line title label: `pk87`, then `eng v0.1.2` on
  PS3 or `eng v0.1.3` on Vita. It uses the game's bitmap glyphs, a dark outline,
  right alignment, and roughly 48-pixel right / 44-pixel bottom insets.
- Accounted for the title background's separate rotated right-hand tile,
  keeping the lettering upright and clear of the logo and menu selections.
- Added a reusable title-version tool, platform version defaults, exact
  preservation checks outside the label rectangle, and tile-orientation tests.
- PS3 release packaging stamps the supplied version onto a clean original
  title background while retaining the other translated archive entries.
  Vita builds stamp their version and packaging rejects a mismatched version.
- Rebuilt and checked both packages. PS3 installer integration checks passed;
  31 Vita tests and two title-label tests pass. Seven Vita archive entries are
  replaced and the other 155 stored payloads remain identical.
- Installed both builds with original backups retained. Title-label placement
  still needs an in-game visual check; Vita hardware remains unverified.

## Vita 0.1.2-vita-preview — 2026-11-04

- Translated Select Hero, Select Team, and deployment's Select Units headings
  with bold italic white/cyan sprites. Extended the requested Bonus heading
  to Bonus Allocation.
- Updated all four menu atlas regions using colors from each original region,
  avoiding dark frame colors in the lettering glow. Other atlas pixels and
  the full native palette remain unchanged.
- Enlarged the narrow team sprite uniformly to 160%, retained its centered
  placement, and kept the duplicated shared selection suffix hidden. The
  SSAD edits now use named properties with exact source-value guards.
- Rebuilt the Objectives sprite on the native gray gradient strip with
  lettering inside its 240 × 80 sampled rectangle. Removed the mismatched
  embedded frame that caused a seam at the banner's bottom.
- Translated both red/blue variants of Attack and Counter, plus the same
  atlas's Quick Command and System banners, preserving their native slots.
- Removed a line break from the map-save introduction so it no longer extends
  into the separate Create a new save? row.
- Verified all six modified CPK entries and 156 unchanged stored payloads;
  all 30 Vita tests pass. Rebuilt the Vita 0.1.2 rePatch playtest ZIP.
- These screen changes require in-game visual confirmation. Hardware rePatch
  compatibility and multi-unit attack paging remain unconfirmed.

## Vita 0.1.1-vita-preview — 2026-11-04

- Replaced the Japanese bonus-allocation heading with **Bonus**, retaining
  bold italic white lettering and a cyan glow in the native 512 × 64 atlas row.
- Added region-only P8 encoding using the existing palette. All other rows,
  palette bytes, and atlas metadata remain unchanged.
- Removed inherited multiline formatting from the bonus confirmation's two
  fixed native text rows. Compact Atk/Def/Spd labels keep all six `%d` values
  on two single-line rows, clear of the Yes/No options. Width checks cover
  two-digit values at the native 38-pixel font size.
- Verified five CPK replacements and 157 unchanged stored payloads. All 27
  Vita tests pass, including new region-preservation and confirmation tests.
- Rebuilt the separate Vita rePatch playtest ZIP. These two screen fixes
  still need in-game visual confirmation; hardware remains unverified.

## Vita 0.1.0-vita-preview — 2026-11-04

### Translation and overflow handling

- Imported 6,708 translated string occurrences: 6,492 in place and 216 in an
  added pool after the original BSS. Longer text is preserved rather than
  shortened to the Japanese byte length.
- Updated 289 table pointers and 51 Thumb MOVW/MOVT address pairs. Preserved
  segment virtual addresses and the original BSS's zero initialization.
- Resolved the first build's 137 ambiguous source matches using neighboring
  literal context and reviewed per-offset overrides. Added 37 audited source
  literals, including Vita-specific save/load messages and fixed terrain names.
- Added exact source-byte checks, per-entry reports, supported inline-record
  capacities, and checks for merged literals/interior references.

### Native spacing, layout, and paging

- Ported proportional spacing to native ARM hooks. All 95 ASCII glyph bounds
  match the Vita font atlas; advances/bearings match the PS3 measurements,
  including the one-pixel reductions for `k` and `s`.
- Synchronized drawing and width measurement and replaced the centered label's
  character-count shortcut with measured width.
- Added explicit Allies/Enemies origins with a 10-pixel gap in both selection
  states.
- Added two-page attack/counter dialogue support, splitting after the second
  newline, holding battle progression for 120 native ticks per page, and using
  the native delta for fast-forward. Rendering retains the second page if the
  normal path resets the quote pointer.
- Audited 4,904 matched quote occurrences, including 28 requiring two pages,
  against four-line, 800-pixel and native buffer byte limits.

### Graphics and packages

- Converted the approved single-line English logo, faithful title selections,
  Objectives, and Level Up! atlas to native Vita GXT P8, preserving palette
  transparency and linear/swizzled layout.
- Ported the two team-banner SSAD property corrections after confirming the
  PS3 and Vita originals were byte-identical.
- Verified four CPK replacements and 158 unchanged stored payloads.
- Added checked Vita3K installation/upgrades/restoration with original backups,
  all-file preflight, package-relative paths, and installed-build records.
- Added a separately named **Vita-PCSG00260 rePatch** folder/ZIP, player
  instructions, sanitized manifest, extracted-file checksums, and ZIP checksum.
  The package includes only the two supported modified game files.

### Public tools and verification

- Added native Vita text/SELF/Thumb/GXT/runtime/build/verification/installation/
  packaging tools, ARM assembly, portable glyph measurements, reviewed text
  overrides, and 25 synthetic/ARM/installer/package tests.
- Added a guard against duplicate numeric CPK replacement IDs, with two
  regression tests. A preview PNG or backup can no longer silently replace a
  binary payload with the same ID.
- Updated the README, platform-specific install/build guides, tool reference,
  developer setup, issue form, and CI dependency setup for both platforms.
- Kept the public PS3 tools' portable path configuration and existing installer
  source. Playtest payloads, game files, license data, modules and plugins remain
  excluded from Git.
- Verified every changed byte in the original loaded segments, all translated
  bytes and rewritten references, 12 branch hooks plus the centered wrapper,
  BSS zero initialization, and the unchanged SCE comment segment.

### Remaining playtesting

The new Vita spacing and paging changes have passed isolated ARM instruction
tests and static build checks, not a complete in-game playthrough. Test long
attack/counter quotes, multi-unit attacks, fast-forward, save/load dialogs,
map returns, and selection layouts. The traced Vita path uses two global
quote buffers; PS3's four-buffer multi-unit implementation is not a Vita
compatibility guarantee. Hardware rePatch execution is unverified.

All displayed public screenshots are still approved PS3/RPCS3 captures. This
Vita preview does not change the PS3 game-patch version.

## Unreleased — public documentation

### Added

- A [complete tool usage guide](docs/TOOLS.md), covering player installation,
  Python setup, local inputs, text extraction/editing, maintained builds,
  wrapping diagnostics, archive/texture/layout work, code inspection,
  packaging, testing, and troubleshooting.
- A command and input/output reference for every Python tool in the public
  repository, including research-only and legacy tools.
- This detailed changelog, separating shipped preview changes, earlier
  translation work, static/integration validation, and pending runtime checks.

### Clarified

- A clean clone is a tools checkout. Working translation tables, reviewed
  metadata, extracted assets and approved translated archives remain local
  maintainer inputs.
- Some commands write reports even in scan-only mode; CSV rewrites and direct
  developer install operations are identified explicitly.
- General fixed-cell estimates are not a replacement for measured
  proportional-font checks or in-game visual testing.

These documentation changes do not create a new game-patch version.

## 0.1.1-preview — 2026-11-04

### Fixed: team-selection banner assembly

- Found that the original team header combines a team-specific sprite and a
  shared Japanese selection suffix sampled from the hero-label region.
- The English atlas already contains the complete phrase **Select Team**.
  Drawing the shared suffix added the tail of **Select Hero**, producing the
  visible combined/overlapping label.
- Changed KDATAPS3.CPK entry **32** to hide that redundant suffix pane and
  center the complete team label at x=271 instead of the old partial-label
  origin x=219.
- Preserved pane geometry, atlas rectangles and the other 161 archive entries.
- Inspected the separate hero-selector layout in entry **33**; it uses one
  complete header sprite and has no separate shared suffix pane. This change
  does not claim a separately reproduced hero-screen defect was fixed.
- Added `selection_banner.py` so the known team-header correction can be
  prepared from a local current English archive.

### Updated test package

- Built a new **0.1.1-preview** Windows installer containing the corrected UI
  archive and the existing proportional text and normal/multi-unit paging.
- Verified that its three reconstructed target files match the installed
  development build.
- Passed install, repeat-install, upgrade, failure rollback, recovery and
  restoration checks on disposable game copies.

### Runtime status

- The banner correction was installed for testing and verified at the archive
  and layout-data level. A fresh in-game check of team and hero selection is
  still requested.
- Multi-unit paging and other presentation changes carried forward from the
  preceding preview still need broader gameplay testing.

## 0.1.0-preview — 2026-11-04

The first packaged Windows patcher preview combined the translation work
below with the new dialogue paging and installer pipeline. Internal packaging
revisions were development candidates, not separate documented public game
releases.

### Battle dialogue: wrapping and missing lines

- Investigated an attack quote that displayed only “That attack won't / work
  on this Super” while its remaining translation existed in the CSV.
- Identified the presentation mismatch: the old fixed character-count wrapper
  produced three or more lines for a battle balloon that displays two.
- Added a glyph-width-based scan over **4,979 battle quotes** using measured
  advances at the battle font size, with room for the quote/continuation
  indent inside an 800-pixel budget.
- Rewrapped **4,607 quotes**, preserving their words, rather than shortening
  every overlong sentence. The reported quote now uses:

  ```text
  That attack won't work on this
  　Super Alloy New Z body!
  ```

- Identified **28 quotes** that still need a second page after rewrapping.
- Added a before/after quote report and checks for native buffer capacity and
  visible line count.
- Updated the general reflow tool to retain measured battle wrapping when
  glyph metrics are available, so later text passes do not restore the old
  character-count layout in this range.

### Normal battle paging

- Added runtime support for a second page in the normal attack/counterattack
  presentation's two native 121-byte quote buffers.
- Split after the second display line without adding new control codes to
  the translation strings. Stored a next-page offset and timer in unused
  buffer-tail bytes.
- Hold the battle state for **120 native ticks per page**, keeping the native
  render path active. Timing follows the native normal/fast-forward increment.
- Restore the selected page when a native delay state reassigns the first-page
  pointer. Single-page quotes retain the normal state-advance path.

### Multi-unit battle paging

- Extended paging to the separate multi-unit path and all **four** of its
  quote buffers, with independent page offsets and timers.
- Reset all four buffers when the native quote copies complete, including
  after buffer reuse for a later sequence.
- Added an explicit native draw call while holding a multi-unit state, because
  that path normally renders inside its individual update states.
- Preserved the renderer's return address and native stack-update behavior.
- Shared splitting/lookup workers with the normal path. The combined paging
  patch uses six guarded hooks and 512 bytes of code, below the font metric
  table.
- Integrated both paths into `build.py --proportional`.

### Level-up graphic

- Confirmed that the untranslated level-up message was texture artwork rather
  than a missing executable string.
- Replaced it with **Level Up!**, following the requested shorter wording and
  the original dark lettering/yellow outline treatment.
- Packed the label across its two native sprite regions in KDATAPS3.CPK entry
  **138**, removing remaining Japanese edge pixels while preserving other
  atlas regions, including the existing **Objectives** banner.

### Windows installer and release pipeline

- Audited the original and translated USRDIR trees. The release modifies
  `EBOOT.BIN`, `DATA/KURODATA/KDATAPS3.CPK`, and
  `DATA/PIECE/PIECE1STPS3.CPK`; the other audited files matched.
- Added a Windows Forms patcher with Browse, Check files, Install English
  patch and Restore originals controls. Players do not need Python.
- Support selection of an RPCS3 root, dev_hdd0/game hierarchy, game root or
  USRDIR, with PARAM.SFO title-ID validation and exact file-hash checks.
- Reconstruct translated files from compressed copy/literal binary
  differences rather than distributing complete game executables/archives.
- For encrypted EBOOT, invoke the player's own RPCS3 `--decrypt` on a temporary
  copy, then verify the original ELF. Also support a manually decrypted
  original ELF through the optional field.
- Stage and verify all replacements before committing changes. Back up
  originals once, use same-volume atomic replacements, and roll back completed
  writes if a later write fails.
- Record installed and previous hashes for managed upgrades and interrupted
  installation recovery. Make repeat installation idempotent.
- Validate backups before restoration and refuse to erase unknown later
  modifications. Keep original backups after restoring.
- Refuse installation/restoration while RPCS3 is running. Preserve saved
  games, licenses and emulator settings outside the replacement list.
- Generate per-file checksums, a release ZIP and a ZIP SHA-256 sidecar.
- Carry forward the existing modified unit-graphics archive as an approved
  input; the installer does not itself create new unit graphics.

### Validation

- Eight paging instruction tests pass in the maintained workspace, including
  both normal buffers, all four multi-unit buffers, every scanned quote,
  speaker changes, pointer resets, buffer reuse, fast-forward, return-address
  preservation, stack setup and confined writes.
- Four importer regression tests pass.
- The maintained executable validator reports **6,898 translations**:
  **6,742 in place**, **156 relocated**, with zero bad, dangling or ambiguous
  references in the validated build.
- Installer integration tests cover wrong-source and damaged-payload
  rejection, exact target reconstruction, rollback/retry, repeat installation,
  upgrades, recovery, backup preservation, restoration refusal after later
  edits, complete restoration and path confinement.
- Automatic RPCS3 decryption, installation and byte-for-byte restoration
  passed on a temporary original game copy.
- Inspected the real installer window and missing-folder validation. The
  executable is unsigned; these tests are not a code-signing or compatibility
  certification.

## Earlier development included in the previews

These changes predate the first packaged installer. They are listed by
feature rather than assigned unrecorded release tags.

### Translation coverage and missing-text fixes

- Maintained English story, battle, menu, description and unit-information
  text, with a reviewed table of 6,898 translated entries.
- Repaired missing Episode 2 title display data: **Battle at the Lake** was
  translated, but its relocated text had been placed in writable runtime
  memory that could overwrite it.
- Moved overflow strings into a separate read-only ELF load segment beyond
  the original allocations, preserving Sony area flags and leaving the
  original writable segment unchanged.
- Replaced broad byte-pattern reference patching with trusted aligned
  virtual-address references, preventing file-offset aliases and unrelated
  binary values from being redirected.
- Limited in-place string capacity at nonzero neighboring data after the
  original terminator, protecting unextracted strings and other data.
- Extended extraction to accept single Japanese characters, and added missed
  short labels including **Res.**, **Air**, **Land**, **Sea** and **Space**.
- Repaired preview-title templates so a title such as **Twilight River** is
  quoted instead of displayed with the literal “time:” suffix.
- Refined briefing/preview wording, including the Forest warning about both
  woods and water reducing weapon power and accuracy.
- Preserved format specifiers and meaningful leading/trailing newlines during
  general reflow, and added exceptions for fields that draw one bank row per
  display line rather than wrapping an entire string.
- Checked all 26 episode-title table entries for nonempty single-line English;
  this was a static table check, not a complete visual pass through every episode.

### Proportional spacing and narrow menu labels

- Identified the actual original font atlas as a 4096x1120 two-channel G8B8
  texture, replacing the earlier incorrect universal-width interpretation.
- Measured 95 printable ASCII glyphs from the game font and patched drawing,
  measurement and centered-text paths to use their advances/bearings.
- Adjusted lowercase **k** and **s** advances by one additional display pixel.
- Replaced space-padding alignment in the pause menu's **Allies / Enemies**
  labels with explicit measured origins for both selected/inactive font sizes,
  retaining a ten-pixel gap and the existing selection colors.
- Shortened the spirit-command list label **Resonance** to **Reson.** so the
  name fits before its SP cost; measured all 22 spirit names against that field.
- Added font metrics/specimens and fit diagnostics. Historical fixed-pitch
  experiments remain research tools and are not the current spacing solution.

### English artwork and native texture handling

- Located the live logo at KDATAPS3.CPK entry **119**, rather than the
  background or thumbnail previously suspected.
- Added the gold/orange, dark-backed, silver-outlined **SUPER ROBOT WARS**
  wordmark, then revised it to one line after feedback.
- Replaced title-menu artwork at entry **118** with English **Start**, **Load**,
  **Continue**, **Episode 1**, **Episode 2**, **Network** and **Download** states.
  Selected options follow the original white/cyan glow and teal styling;
  inactive options use outlined silver-blue lettering and blue panels.
- Added the English **Objectives** banner in entry **138** while preserving
  the remaining atlas content.
- Added a native ARGB codec that reads header dimensions and distinguishes
  Morton-swizzled `0x85` from linear `0xA5` textures, instead of treating all
  textures as 512 pixels wide.
- Verified byte-identical no-edit texture round-trips and exact encoding of
  prepared replacements. Targeted CPK rebuilds validate untouched payloads
  and round-trip changed entries to preserve accumulated artwork changes.

### Public repository and testing materials

- Added the public toolchain and installer source under the existing MIT code
  license, with configurable local original/RPCS3 paths instead of developer
  account paths.
- Added a front-facing README showing the latest faithful title-menu capture,
  clean prelude and Episode 1 briefing screenshots, plus capture provenance.
- Added development/release notes, an issue template and Windows CI checks
  for portable tests and installer compilation.
- Pointed players to Discord for current test builds while excluding game
  files, license keys, working translation data and release payloads from Git.

## Known limits and current testing requests

- No full-game playthrough or exhaustive visual review is claimed. Report
  remaining missing text, overlaps, awkward wording, untranslated graphics,
  crashes and progression problems with reproduction details.
- Runtime page timing and visibility need confirmation across attacks,
  counterattacks and multi-unit sequences at normal and fast-forward speed.
- Recheck team and hero selection, prebattle deployment, Quick Command,
  weapon lists, and the early End Phase prompt across the current previews.
- Several menus have static or measured fit checks, but passing those checks
  does not prove every font size or animation state displays correctly.
- The preview targets are Japanese PS3 NPJB00514 in RPCS3 and Vita PCSG00260
  in Vita3K. Other regions, revisions, and Vita hardware remain unverified.
- A clean public clone skips two data-dependent paging scans without the
  maintainer's quote report. Full builds and installer integration tests need
  local original game files and maintained build inputs.
- The preview installer is unsigned. Checksums detect corruption and wrong
  versions; they do not authenticate a publisher.

See [tool instructions](docs/TOOLS.md), [battle implementation notes](docs/BATTLE_DIALOGUE.md),
[selection-banner notes](docs/SELECTION_BANNERS.md), and [the release pipeline](docs/PATCHING_PIPELINE.md).
