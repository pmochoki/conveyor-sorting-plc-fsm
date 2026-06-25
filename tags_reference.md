# PLC & HMI Tag Reference — Conveyor Sorting FSM

Create these in TIA Portal's PLC tag table before importing the SCL source
(the FB references them only as parameters, but your OB1 call needs real
I/O addresses behind them). Addresses below assume a single S7-1200/1500
CPU with onboard digital I/O — adjust to your actual hardware config.

## Digital Inputs (%I)

| Tag name        | Address | Description                                   |
|------------------|---------|------------------------------------------------|
| PartPresent      | %I0.0   | Entry photoelectric sensor                     |
| HeightLow        | %I0.1   | Low height beam (broken = part taller than T1) |
| HeightHigh       | %I0.2   | High height beam (broken = part taller than T2)|
| PartAtSorter     | %I0.3   | Part has reached the pusher station            |
| BinAFull         | %I0.4   | Bin A full sensor                              |
| BinBFull         | %I0.5   | Bin B full sensor                              |
| BinCFull         | %I0.6   | Bin C full sensor                              |
| EStop            | %I0.7   | Emergency stop (wire as normally-closed)       |

## Digital Outputs (%Q)

| Tag name      | Address | Description            |
|----------------|---------|--------------------------|
| ConveyorMotor | %Q0.0   | Conveyor belt motor contactor |
| PusherA       | %Q0.1   | Bin A diverter/pusher   |
| PusherB       | %Q0.2   | Bin B diverter/pusher   |
| PusherC       | %Q0.3   | Bin C diverter/pusher   |
| FaultLamp     | %Q0.4   | Red stack light / fault indicator |
| ReadyLamp     | %Q0.5   | Green stack light / ready indicator |

## HMI tags (WinCC) — bind these to screen buttons/indicators

| Tag name        | Type | Used for                                  |
|------------------|------|---------------------------------------------|
| ManualMode       | Bool | Toggle switch: Auto / Manual override       |
| ManualConveyor   | Bool | Manual jog button: conveyor motor           |
| ManualPusherA/B/C| Bool | Manual jog buttons: each pusher             |
| ManualReset      | Bool | "Reset Fault" button                        |
| StateOut         | Int  | Drives a text/state indicator (0=Idle, 1=Transport, 2=Sorting, 3=Fault) |
| PartCountA/B/C   | Int  | Numeric displays for parts sorted per bin   |
| FaultLamp        | Bool | Red indicator lamp on screen                |
| ReadyLamp        | Bool | Green indicator lamp on screen              |

These are all simple Bool/Int tags — no special HMI scripting required for
a first version. Bind each one to a button or indicator object in the
WinCC screen editor.
