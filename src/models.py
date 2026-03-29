"""Dataclasses and factories for the simulation state."""

from dataclasses import dataclass

from src.config import DEFAULT_ECONOMY_SPECS, DEFAULT_TOTAL_ROUNDS


@dataclass
class EconomyState:
    name: str
    P: int
    S: int
    M: int
    O: int
    R: int
    Y: int = 0


@dataclass
class RoundResult:
    round_num: int
    economy: str
    scientist_action: str
    artisan_action: str
    society_action: str
    incumbent_action: str
    P: int
    S: int
    M: int
    O: int
    R: int
    I: int
    A: int
    gain: int
    Y: int
    regime: str


@dataclass
class SimulationSettings:
    total_rounds: int = DEFAULT_TOTAL_ROUNDS
    macro_enabled: bool = True
    feedback_enabled: bool = True
    advanced_mode: bool = False


def create_default_economies() -> list[EconomyState]:
    return [EconomyState(**economy_spec) for economy_spec in DEFAULT_ECONOMY_SPECS]
