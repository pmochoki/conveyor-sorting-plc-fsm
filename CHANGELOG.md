# Changelog

## [Unreleased]

### Fixed
- `TonPush` timer instance was not reset when the FSM entered `FAULT`
  mid-`SORT_ACTION`. If a fault (e-stop or full bin) interrupted an
  active pusher dwell, the timer kept running in the background; on the
  next automatic recovery the following part's dwell time could be
  truncated instead of the full 300 ms. Fixed by resetting
  `TonPush(IN := FALSE, PT := T#300MS)` on `FAULT` entry, mirroring the
  existing reset pattern already used in Manual mode.

### Added
- `fsm_logic_check.py` — standalone Python mirror of the FSM's
  classification and dwell-timing logic, for validating behavior without
  opening TIA Portal. Includes a regression test for the timer-reset fix
  above (confirms a part sorted immediately after a fault+reset still
  gets the full 300 ms dwell).
