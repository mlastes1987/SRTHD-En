# Super Robot Wars HD — English Translation

An English fan translation of **Super Robot Taisen HD / Super Robot Wars HD**
for **PS3 / RPCS3 (NPJB00514)** and **Vita / Vita3K (PCSG00260)**.

[Download the first public release, 0.89](https://github.com/mlastes1987/SRTHD-En/releases/tag/v0.89).
**scoutsception** playtested the Vita translation and reported dialogue, menu,
and layout issues throughout development.

| Platform | Version | Package |
|---|---|---|
| PS3 — NPJB00514 | **0.89** | Windows RPCS3 patcher (`SRWT1-HD-English-0.89.zip`) |
| Vita — PCSG00260 | **0.89** | Python patcher that generates a rePatch overlay (`SRW-HD-Vita-PCSG00260-English-0.89-rePatch-Patcher.zip`) |

Both packages passed automated text and patch checks. Vita received extensive
playtesting. PS3 still needs broader in-game testing, and Vita hardware
compatibility remains unverified.

![Current PS3 English title screen with the faithful menu artwork and Continue highlighted](docs/screenshots/title-screen.png)

## What's been done

The PS3 translation includes **6,898 validated entries**, English story and
battle dialogue, menus, descriptions, and unit information. It also includes:

- A single-line **Super Robot Wars** logo and faithful English title-menu artwork.
- Measured proportional spacing, episode-title corrections, and menu overlap fixes.
- English **Objectives**, **Battle Report**, and **Level Up!** graphics.
- Pixel-aware battle wrapping and second pages, including PS3 multi-unit attacks.
- A Windows patcher with file checks, backups, upgrades, and restoration.

The Vita port reuses the translation and artwork, with **6,711 translated string
occurrences**, including 291 relocated to fit the English text. It adds:

- Native ARM spacing hooks matching the PS3's 95 measured ASCII glyphs, including tighter `k` and `s`.
- Two-page attack/counter dialogue support and native fast-forward timing.
- Reviewed Vita save-data messages, terrain names, and ambiguous shared labels.
- Allies/Enemies spacing and the team-selection banner correction.
- Faithful **Select Hero**, **Select Team**, **Select Units**, and **Bonus Allocation** headings.
- English Attack/Counter battle banners and corrected Objectives placement.
- Compact bonus confirmation rows preserving all six stat values, plus a corrected map-save prompt.
- Native Vita GXT artwork conversion, build verification, checked Vita3K installation, and rePatch packaging tools.

Both title screens include a small, inset two-line `pk87` / `eng vNUMBER`
label. The number is baked from the build version.

### Version 0.89

The release standardizes **New Super Alloy Z**, revises Zeong's line about
mistakes made in youth, and corrects the order of arguments in six battle-log
messages. Vita now has English **Upload**, **Download**, **Destroyed Units**,
and **Spirit Command Target** banners.

### December 7, 2026 playtest update

The upgrade item and its pickup message now say **Shell Weapon +**. The
intermission option now reads **Remove Unit**.

### December 4, 2026 playtest update

The stage-clear save prompt and **Part 2** unlock messages use one line
per native text row. Team assembly now shows **Select Team Members** and
the prompt reads “Choose your team members.”

The previews use **Zeta Gundam**, **Waverider Crash**, and **Pikadron**.
The intermission progress line is shorter to fit larger episode and turn
counts, for example **Ep.10 <150 turns>**. The updated screens still need
an in-game check.

### December 3, 2026 playtest update

The story and unit dialogue review is complete. The previews include
**4,134 revised entries** across opening narration, mission cards, endings,
battle dialogue, and player prompts. The second persuasion pass checked
**1,340 lines across 53 unit blocks** against the narrower dialogue box.
All **4,979 battle quote rows** fit on a single two-row page in the text audit.

The attack selection menu now shows **Select Weapon** in English. The
upgrade item, its description, and its pickup message use **Ranged** to match
the weapon category. The **Photon Engine** pickup no longer includes a stray
character, and Getter Poseidon's reaction now reads **“Heh! Barely felt it!”**

Earlier December 3 fixes keep the three-dash placeholder inside the
**Upgrade Item** list and restore the Nu Gundam line **“This Nu Gundam isn't
just for show!”**

### December 2, 2026 playtest update

The enemy reinforcement notice uses one line in the map popup. Four
Hyaku Shiki persuasion quotes now fit the two visible dialogue rows,
and battle dialogue uses **Battle Beast** and **Mechasaur**.

Unit Stats and the battle forecast display two-letter English codes for
persistent spirit effects. The codes stay in fixed slots as effects light
up, such as **Fo** for Focus and **Fl** for Flash. Weapon categories use
shorter labels, the terrain legend uses **A / L / W / S** for air, land,
water, and space, and two battle lines now spell **Alpha Azieru** correctly.

### November 30, 2026 playtest update

Both builds give **Mountain** and **HQ** room in the MAP strip and keep the
**Out** and **In** labels clear of the Screen Zoom arrows. The **Spirit
Commands** heading is in English on both the command panel and the Unit
Stats screen. The two reported Zssa persuasion quotes now fit the two
visible dialogue rows.

### November 23, 2026 playtest update

Both previews restore Dom's **Giant Bazooka** name and use **Reason** and
**Valor** for the two Hero spirit commands. **Photon Engine** fits beside
its quantity, and the withdrawal prompt keeps the warning and reward on
separate rows. The **Unit List**, **Withdraw Unit**, **Spirit Commands**,
and **Enemy Roster** headings are in English. Vita also places each
deployment label beside its own button icon.

### November 22, 2026 playtest update

Both builds keep intermission help on one line and fit upgrade effects inside
their panels. **Aiming Corrector** shows its hit bonus above the target unit,
and **Haro** shows a short preview with all seven stat increases listed in
the confirmation. The **Upgrade Unit** and **Upgrade Item** banners are now
in English, and **(End)** aligns to the right inside the map-clear box.

Headless checks passed for all eight intermission help descriptions, 50 item
effect rows, and both release packages. The updated layouts are ready for
an in-game visual check.

### November 20, 2026 playtest update

- **Both platforms:** Shorter terrain names, a one-line early End Phase
  warning, an English **Battle Report** banner, and a repaired **Level Up!**
  graphic.
- **Vita:** English prebattle deployment instructions and button hints,
  shorter choices within Quick Command, a dedicated **P** column for
  weapons usable after moving, and single percent signs on map modifiers.
  Battle and persuasion dialogue now pass each row separately to the
  renderer to address repeated and cut-off text.

Earlier previews also improved the spacing for **Evade** and **Recover**,
translated the terrain next to **MAP**, and fixed the Upgrade Item
placeholder and team selection prompt.

## Screenshots

### Translated prelude

![English prelude narration over Gilgilgan and the super robots](docs/screenshots/prelude.png)

### Episode title and mission briefing

![Episode 1 title card and English mission briefing](docs/screenshots/episode-briefing.png)

All screenshots shown here are **PS3 / RPCS3 captures**. The title image is the
latest approved title-menu capture from November 4, 2026, showing the faithful
English selections. [Capture details](docs/screenshots/README.md) record their
dates. Vita screenshots will be added after clean in-game captures are verified.

## Install and report issues

### PS3 / RPCS3

1. Install your own Japanese **NPJB00514** game and confirm it boots in RPCS3.
2. Download the PS3 installer ZIP from [GitHub Releases](https://github.com/mlastes1987/SRTHD-En/releases/tag/v0.89).
3. Close RPCS3, extract the complete patcher package, and run **SRW English Patcher.exe**.
4. Select RPCS3 and the installed game folder, then install the English patch.

Keep the patcher's backups for restoration and upgrades. PS3 players do not
need Python. See the [PS3 installation guide](docs/TOOLS.md#player-installation).

### Vita / PCSG00260

Download the **Vita rePatch Patcher ZIP** from [GitHub Releases](https://github.com/mlastes1987/SRTHD-En/releases/tag/v0.89).
Use Python 3.10+ and your own original game files, including a decrypted SELF
exported from Vita3K, to generate the `rePatch/PCSG00260` overlay.
The Vita guide covers both creating and installing the overlay.

- **Vita hardware:** follow the [Vita playtest guide](docs/VITA_INSTALL.md) to place the overlay under `ux0:rePatch/PCSG00260` with a working rePatch plugin.
- **Vita3K:** back up the two original files, then copy the contents of `rePatch/PCSG00260` into the installed `ux0/app/PCSG00260` folder. The guide also covers optional checked installation with Python.

For the latest build, check **Shell Weapon +** in the upgrade item list
and pickup message, and **Remove Unit** in the intermission menu.

For the December 4 fixes, check the save prompt after clearing Part 1, the
Part 2 unlock notice, the team assembly prompt and banner, and the
intermission progress line with a three-digit turn count.

For the dialogue pass, compare the opening and ending narration, mission
cards, and unit lines during attacks and persuasion. Please flag anything
that sounds stiff, changes the meaning, or cuts off on screen. Check the
**Select Weapon** banner, **Ranged Weapon +** item, **Photon Engine** pickup,
Getter Poseidon’s hit reaction, and the reported Gundam F91 persuasion line.

Please also check the enemy reinforcement notice and Hyaku Shiki's persuasion
success and failure dialogue. Activate Focus, Flash, or another persistent
spirit and check that its code lights up without moving the other indicators in Unit Stats or the
battle forecast. Check the short weapon categories, the terrain legend,
and Alpha Azieru's battle lines. Check Mountain and HQ in the MAP strip,
the Screen Zoom labels, and Zssa's persuasion dialogue. Also check the English roster and spirit
headings, the withdrawal confirmation, and Vita deployment button spacing. On both platforms,
please also check the intermission help bar, the Haro and
Aiming Corrector preview and confirmation panels, and the **(End)** label
after clearing a map. On Vita, please also check deployment, Quick Command,
weapon lists, early End Phase, and longer battle and persuasion dialogue,
including page transitions and fast-forward.
Include the **platform, title ID, build version, emulator version or Vita
firmware, episode, unit/attack or menu, and reproduction steps**. Screenshots
help with missing, cut-off, or overlapping text.

Feedback is welcome on [Discord](https://discord.gg/DwR2jxj5b) or through
[GitHub Issues](https://github.com/mlastes1987/SRTHD-En/issues/new?template=bug_report.yml).

## What's in this repository

| Location | Contents |
|---|---|
| [`tools/`](tools) | PS3 and Vita text, spacing, paging, archive/texture, validation, installation, and packaging tools |
| [`installer/`](installer) | PS3 Windows patcher source and integration-test harness |
| [`docs/`](docs) | Tool instructions, development notes, platform guides, and screenshots |

This is a **source/tools repository**. Game files, patched executables and
archives, release ZIPs, license keys, saves, and emulators are excluded from Git.
Vita glyph measurements and reviewed source-text overrides are included; full
working translation tables and approved artwork remain maintainer-local inputs.
A clean clone is not a complete translation build workspace.

Start with the [tool usage guide](docs/TOOLS.md), [development setup](docs/DEVELOPMENT.md),
[Vita developer guide](docs/VITA_PORT.md), [Vita player guide](docs/VITA_INSTALL.md),
or [PS3 release pipeline](docs/PATCHING_PIPELINE.md). The
[detailed changelog](CHANGELOG.md) records changes and remaining test coverage.

## Platform and license

Supported development targets are Japanese **PS3 NPJB00514** and **Vita
PCSG00260 v1.00**. Other regions and revisions have not been verified. The
PS3 installer is an unsigned Windows application. The Vita package generates
a rePatch overlay from a matching copy of the game.

Project code is distributed under the existing [MIT license](LICENSE). Game
artwork and screenshots belong to their respective rights holders and are not
covered by the code license. This is an unofficial fan project, unaffiliated
with the original developers or publishers.
