You are helping me build a portfolio project: a Siemens TIA Portal PLC
program for a conveyor sorting system, written in SCL (IEC 61131-3).

I already have a working FB called FB_ConveyorSortFSM in
conveyor_sort_fsm.scl that sorts parts into 3 bins (A/B/C) based on
height, with manual HMI override, fault handling on e-stop/full bin,
and per-bin part counters. I also have tags_reference.md (PLC I/O +
HMI tag list) and a README.md.

I can't run TIA Portal or PLCSIM from inside Cursor — that part has to
happen in the actual TIA Portal application on Windows. What I need
from you, working only with plain text files:

1. Review conveyor_sort_fsm.scl for correct Siemens SCL syntax (S7-1500
   style, # prefix for local/parameter references, proper TON instance
   usage) and flag anything that looks like it wouldn't import cleanly
   via TIA Portal's "External Source Files" feature.

2. Add a 4th sort category if I ask for it (e.g. a 2nd height threshold
   becomes 3 thresholds -> 4 bins), keeping the same state pattern.

3. Write a short CHANGELOG.md entry style for each change you make, so
   my GitHub history reads like real engineering iteration, not a
   single dump.

4. Optionally, write a small standalone Python script (using the same
   thresholds and timing as the SCL) that reproduces the FSM's
   decision logic only — NOT a PLC replacement, just a quick way for
   me to sanity-check classification logic without opening TIA Portal
   every time. Keep it under 100 lines, no GUI needed.

5. Help me write clear, specific Git commit messages as I go (e.g.
   "Add fault-on-full-bin check to TRANSPORT_TO_BIN state" rather than
   "update code").

Do not invent TIA Portal screenshots, PLCSIM output, or WinCC screen
designs — those only exist once I've actually built them in the real
application, and I'll bring you the real results to document afterward.
