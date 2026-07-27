# conveyor-sorting-plc-fsm

**Project name**: `conveyor-sorting-plc-fsm`
**Domain focus**: Industrial automation, PLC programming, sensor-based sorting logic.

A height-based conveyor sorting system implemented as a real PLC program
(Siemens TIA Portal, SCL) and simulated in PLCSIM, with a WinCC HMI screen
for manual override and live status monitoring. This is a from-scratch PLC
rebuild of an earlier Python finite-state-machine simulation of the same
sorting logic.

---

### What the system does

A part travels down a conveyor past two height sensors, gets classified
into one of three categories (short / medium / tall), continues to a
sorter station, and is pushed off the conveyor into the matching bin
(A / B / C) by a pneumatic-style pusher.

The control logic is a finite state machine with four states:

- **IDLE** — conveyor running, waiting for a part, classifying it the
  instant it passes the height sensors
- **TRANSPORT_TO_BIN** — part travels to the sorter position
- **SORT_ACTION** — the correct pusher fires for a fixed dwell time
- **FAULT** — triggered by e-stop or a full target bin; requires a
  manual reset

---

### Why this matters in industrial automation

Real sorting/packaging lines run exactly this pattern: sensor-driven
classification, a state machine coordinating actuators, and a HMI layer
for operators to intervene without touching the PLC program itself.
Building it end-to-end — PLC logic, simulation, and HMI — demonstrates
the full automation engineering loop, not just the control algorithm.

---

### Project structure

- `conveyor_sort_fsm.scl` — SCL source for the `FB_ConveyorSortFSM`
  function block. Import via TIA Portal's **External Source Files**
  feature (no Openness/VCI license required).
- `tags_reference.md` — PLC I/O tag table and WinCC HMI tag list to
  create before importing the source.
- `fsm_logic_check.py` — standalone Python mirror of the FSM's decision
  logic (classification thresholds + dwell timing only). **Not a PLC
  simulator or a substitute for PLCSIM** — it exists so the logic can be
  sanity-checked without opening TIA Portal every time. See "Status"
  below for what it does and doesn't prove.
- `README.md` — this file.

---

### Status

- **Logic validated** (Python mirror, `fsm_logic_check.py`): classification
  thresholds, all four state transitions, fault-on-full-bin, and
  manual-reset recovery all behave correctly across a multi-part run.
- **Bug found and fixed**: the `TonPush` timer instance wasn't reset when
  the FSM entered `FAULT` mid-sort. If a fault interrupted `SORT_ACTION`,
  the timer kept counting in the background; after reset, the *next*
  part's pusher dwell could be truncated instead of running the full
  300 ms. Fixed by resetting `TonPush(IN := FALSE, ...)` on `FAULT` entry,
  same pattern already used for Manual mode. Regression-tested in the
  Python mirror.
- **Not yet done**: real import into TIA Portal, compile, and PLCSIM
  run. TIA Portal is Windows-only software with no Linux/macOS build, so
  this step happens on separate hardware/VM access. This README will be
  updated with real PLCSIM behavior once that step is complete — nothing
  here claims PLCSIM output that hasn't actually been produced.

---

### How to bring this into TIA Portal

1. Create a new project, add your CPU (S7-1200 or S7-1500 — either
   works with this logic), and build the tag table from
   `tags_reference.md`.
2. Right-click the PLC → **External Source Files** → **Add new
   external file** → select `conveyor_sort_fsm.scl`.
3. Right-click the file → **Generate blocks from source**. This
   creates `FB_ConveyorSortFSM` in your Program Blocks folder.
4. Call the FB once per cycle from OB1 (Main), wiring each
   `VAR_INPUT`/`VAR_OUTPUT` parameter to the tags from the reference
   table.
5. Compile, download to PLCSIM, and force the input tags to step
   through a part's journey (PartPresent → HeightLow/High →
   PartAtSorter) to watch the state machine run.

---

### WinCC HMI

Add a single screen with:
- An Auto/Manual toggle bound to `ManualMode`
- Three manual jog buttons (`ManualPusherA/B/C`) plus a conveyor jog
  button, all only meaningful when in Manual mode
- A "Reset Fault" button bound to `ManualReset`
- Status indicators bound to `ReadyLamp` / `FaultLamp`
- Numeric displays for `PartCountA/B/C`

---

### Portfolio highlights

- Real IEC 61131-3 SCL, not just a software simulation of the logic
- Manual/Auto override pattern — a common real-world HMI requirement,
  not present in the original Python version
- Fault handling tied to physical conditions (e-stop, full bin), with
  a deliberate manual-reset requirement rather than auto-clearing
