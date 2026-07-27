"""
fsm_logic_check.py

Standalone sanity check for the classification + timing logic in
conveyor_sort_fsm.scl. This is NOT a PLC replacement or simulator --
it mirrors only the decision logic (height -> bin, dwell timing) so
you can validate behavior quickly without opening TIA Portal.

Same thresholds/timing as the SCL:
  - HeightHigh broken -> tall  -> bin C
  - HeightLow  broken -> med   -> bin B
  - neither broken    -> short -> bin A
  - pusher dwell: 300 ms (mirrors T#300MS)
"""

from __future__ import annotations
from dataclasses import dataclass, field

IDLE, TRANSPORT_TO_BIN, SORT_ACTION, FAULT = 0, 1, 2, 3
DWELL_MS = 300


@dataclass
class ConveyorSortFSM:
    state: int = IDLE
    target_bin: int = 0  # 1=A, 2=B, 3=C
    elapsed_ms: int = 0
    part_count: dict[str, int] = field(default_factory=lambda: {"A": 0, "B": 0, "C": 0})

    def classify(self, height_low: bool, height_high: bool) -> int:
        if height_high:
            return 3  # tall -> C
        if height_low:
            return 2  # medium -> B
        return 1  # short -> A

    def step(
        self,
        dt_ms: int,
        part_present: bool = False,
        height_low: bool = False,
        height_high: bool = False,
        part_at_sorter: bool = False,
        bin_full: dict[str, bool] | None = None,
        e_stop: bool = False,
        manual_reset: bool = False,
    ) -> None:
        bin_full = bin_full or {"A": False, "B": False, "C": False}

        if self.state == IDLE:
            if part_present:
                self.target_bin = self.classify(height_low, height_high)
                self.state = TRANSPORT_TO_BIN

        elif self.state == TRANSPORT_TO_BIN:
            if part_at_sorter:
                bin_letter = {1: "A", 2: "B", 3: "C"}[self.target_bin]
                if bin_full[bin_letter]:
                    self.state = FAULT
                else:
                    self.state = SORT_ACTION
                    self.elapsed_ms = 0

        elif self.state == SORT_ACTION:
            self.elapsed_ms += dt_ms
            if self.elapsed_ms >= DWELL_MS:
                bin_letter = {1: "A", 2: "B", 3: "C"}[self.target_bin]
                self.part_count[bin_letter] += 1
                self.state = IDLE
                self.elapsed_ms = 0

        elif self.state == FAULT:
            self.elapsed_ms = 0  # mirrors TonPush(IN:=FALSE) reset in FAULT
            if not e_stop and manual_reset:
                self.state = IDLE

        if e_stop:
            self.state = FAULT


if __name__ == "__main__":
    fsm = ConveyorSortFSM()

    fsm.step(10, part_present=True, height_high=True)
    print(f"After classification: state={fsm.state}, target_bin={fsm.target_bin}")

    fsm.step(10, part_at_sorter=True)
    print(f"After reaching sorter: state={fsm.state}")

    while fsm.state == SORT_ACTION:
        fsm.step(10)
    print(f"After dwell complete: state={fsm.state}, part_count={fsm.part_count}")

    fsm2 = ConveyorSortFSM()
    fsm2.step(10, part_present=True, height_low=True)
    fsm2.step(10, part_at_sorter=True)
    fsm2.step(200)
    fsm2.step(10, e_stop=True)
    assert fsm2.state == FAULT
    fsm2.step(10, manual_reset=True)
    assert fsm2.state == IDLE and fsm2.elapsed_ms == 0

    fsm2.step(10, part_present=True, height_low=True)
    fsm2.step(10, part_at_sorter=True)
    ticks = 0
    while fsm2.state == SORT_ACTION:
        fsm2.step(10)
        ticks += 1
    print(f"Post-fault sort dwell: {ticks * 10} ms (expected 300 ms, not truncated)")
