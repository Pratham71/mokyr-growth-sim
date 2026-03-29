"""Scenario presets for the simulation's simple mode."""

from src.config import SCENARIO_PRESETS


def get_scenario_actions(scenario_name: str) -> dict[str, str]:
    try:
        return dict(SCENARIO_PRESETS[scenario_name])
    except KeyError as exc:
        raise ValueError(f"Unknown scenario: {scenario_name}") from exc


def list_available_scenarios() -> list[str]:
    return list(SCENARIO_PRESETS.keys())
