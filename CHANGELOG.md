# Changelog

All notable changes to this project are documented here.
Format: [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).
Versioning: [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Fixed

- CI now validates the component XML identifiers and version against the engine.
  The previous workflow called the installed-system diagnostic and ignored its
  failure, so it did not actually test the repository template.

## [1.9.0] — 2026-12-10

### Changed

- Number row on Shift is now: 1 • 2 ─ 3 ＞ 4 □ 5 ∧ 6 ∨ 7 ¬ 8 ✳ 9 ⊕ 0 ∅.

## [1.8.0] — 2026-12-08

### Changed

- The number row no longer gives Tamil numerals. Shift + 1..0 now gives
  graph-shape symbols that match the count: • ⇄ △ □ ⬠ ⬡ ⑦ ⑧ ⑨ ∅.
- The Tamil numerals and circled digits are kept in the source as
  TAMIL_NUMERALS / CIRCLED_NUMERALS; one assignment switches the row back.

## [1.7.0] — 2026-12-07

### Added

- Tamil numerals on the number row: Shift + 1..0 gives ௧ ௨ ௩ ௪ ௫ ௬ ௭ ௮ ௯ ௦.
- AltGr + 1..0 gives back the ASCII symbols Shift used to produce (! @ # $ % ^ & * ( )).

## [1.6.0] — 2026-12-02

### Fixed

- A vowel now compounds with the consonant before the cursor even when
  backspaces or other characters came in between: க ட <bs> உ = கு,
  க <space> <bs> உ = கு. The composer tracks the text it produced instead of
  only the previous key.

## [1.5.0] — 2026-11-25

### Changed

- Backspace now distinguishes the two kinds of sign:
  a deleted **short** sign frees the consonant (க + அ <bs> + அ = க்),
  a deleted **long** sign keeps the long form available (க + அ + அ <bs> + அ = கா).

## [1.4.0] — 2026-11-25

### Added

- Backspace after a vowel sign leaves the consonant bare, so the next vowel
  attaches to it again: க + அ <bs> + அ = க், ச + இ <bs> + உ = சு.

## [1.3.0] — 2026-11-25

### Added

- Typing the same short vowel twice now gives the long vowel (நெடில்):
  அ + அ = ஆ, இ + இ = ஈ, க + இ + இ = கீ, ள + ஒ + ஒ = ளோ.
- The virama doubles too: க + அ + அ = கா.
- Caps Lock still works unchanged and still wins when used.

### Changed

- A vowel is held in the preedit for one keystroke, so it can be promoted
  instead of duplicated. Any other key commits it first.

## [1.2.0] — 2026-11-12

### Fixed

- Component file is now installed to `/usr/share/ibus/component`, the only
  directory IBus scans. The previous `~/.local/share/ibus/component` location
  made the layout appear in Settings while typing did nothing.

### Added

- `doctor.sh` — eight-section diagnosis (session, bindings, component location,
  name match, layout logic, IBus registry, GNOME sources, engine log).
- `--no-sudo` install mode (`IBUS_COMPONENT_PATH` via `~/.config/environment.d`).
- `--system` install mode for all users.
- Engine log at `~/.cache/tamil-custom/engine.log`.
- Installer verifies `ibus list-engine` and reports the result.
- Registry cache is cleared and rebuilt on install and uninstall.

## [1.1.0] — 2026-11-12

### Fixed

- D-Bus name mismatch: the component declared `org.local.IBus.TamilCustom`
  while the engine claimed `org.freedesktop.IBus.TamilCustom`, so the daemon
  could never attach to the engine process.

### Added

- `--check` flag: prints the component `<name>` and the engine name side by side.
- Startup, name-ownership and first-key-event logging.

## [1.0.0] — 2026-11-12

### Added

- Tamil IBus engine: qwerty key map, consonant + vowel composition,
  Caps Lock long vowels, Shift grantha layer.
- Per-user and system installers.
- `layout-chart.html` generated from the layout data.
- 183-check test suite covering the full மெய் + உயிர் table.

[1.2.0]: https://github.com/prasanth-nature/tamil-keyboard/releases/tag/v1.2.0
[1.1.0]: https://github.com/prasanth-nature/tamil-keyboard/releases/tag/v1.1.0
[1.0.0]: https://github.com/prasanth-nature/tamil-keyboard/releases/tag/v1.0.0
