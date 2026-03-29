"""Core simulation formulas and round-processing logic."""

from collections.abc import Sequence
from dataclasses import replace

from src.actions import (
    apply_artisan_action,
    apply_incumbent_action,
    apply_scientist_action,
    apply_society_action,
    )
from src.config import INNOVATION_MAX
from src.models import EconomyState, RoundResult
from src.utils import clamp_stock


def calculate_innovation_score(state: EconomyState, round_num: int, macro_enabled: bool) -> int:
    macro_shock = 2 if macro_enabled and round_num == 2 else 0
    innovation = min(state.P, state.S) + state.M + macro_shock
    return min(innovation, INNOVATION_MAX)


def calculate_adoption_score(state: EconomyState, innovation_score: int) -> int:
    return innovation_score + state.O - state.R


def calculate_growth_gain(adoption_score: int) -> int:
    if adoption_score <= 3:
        return 0
    if adoption_score <= 7:
        return 1
    if adoption_score <= 11:
        return 2
    return 3


def classify_regime(gain: int) -> str:
    if gain == 0:
        return "Stagnation"
    if gain == 1:
        return "Weak Growth"
    if gain == 2:
        return "Acceleration"
    return "Takeoff"


def apply_positive_feedback(state: EconomyState, gain: int, feedback_enabled: bool) -> EconomyState:
    if not feedback_enabled or gain < 2:
        return state
    return replace(state, P=clamp_stock(state.P + 1), S=clamp_stock(state.S + 1))


def simulate_round(
    state: EconomyState,
    round_num: int,
    scientist_action: str,
    artisan_action: str,
    society_action: str,
    incumbent_action: str,
    macro_enabled: bool,
    feedback_enabled: bool,
) -> tuple[EconomyState, RoundResult]:
    updated_state = apply_scientist_action(state, scientist_action)
    updated_state = apply_artisan_action(updated_state, artisan_action)
    updated_state = apply_society_action(updated_state, society_action)
    updated_state = apply_incumbent_action(updated_state, incumbent_action)

    innovation_score = calculate_innovation_score(updated_state, round_num, macro_enabled)
    adoption_score = calculate_adoption_score(updated_state, innovation_score)
    gain = calculate_growth_gain(adoption_score)
    regime = classify_regime(gain)

    state_after_output = replace(updated_state, Y=updated_state.Y + gain)
    result = RoundResult(
        round_num=round_num,
        economy=state_after_output.name,
        scientist_action=scientist_action,
        artisan_action=artisan_action,
        society_action=society_action,
        incumbent_action=incumbent_action,
        P=state_after_output.P,
        S=state_after_output.S,
        M=state_after_output.M,
        O=state_after_output.O,
        R=state_after_output.R,
        I=innovation_score,
        A=adoption_score,
        gain=gain,
        Y=state_after_output.Y,
        regime=regime,
    )
    return apply_positive_feedback(state_after_output, gain, feedback_enabled), result


def _resolve_action_bundle(
    round_actions: dict[str, dict[str, str] | Sequence[dict[str, str]]],
    economy_name: str,
    round_index: int,
) -> dict[str, str]:
    action_config = round_actions[economy_name]
    if isinstance(action_config, dict):
        return dict(action_config)
    if not action_config:
        raise ValueError(f"No actions configured for {economy_name}")
    action_position = min(round_index, len(action_config) - 1)
    return dict(action_config[action_position])


def simulate_all_rounds(
    states: list[EconomyState],
    total_rounds: int,
    round_actions: dict[str, dict[str, str] | Sequence[dict[str, str]]],
    macro_enabled: bool,
    feedback_enabled: bool,
) -> tuple[list[EconomyState], list[RoundResult]]:
    current_states = [replace(state) for state in states]
    history: list[RoundResult] = []

    for round_num in range(1, total_rounds + 1):
        next_states: list[EconomyState] = []
        for state in current_states:
            action_bundle = _resolve_action_bundle(round_actions, state.name, round_num - 1)
            updated_state, result = simulate_round(
                state=state,
                round_num=round_num,
                scientist_action=action_bundle["scientist_action"],
                artisan_action=action_bundle["artisan_action"],
                society_action=action_bundle["society_action"],
                incumbent_action=action_bundle["incumbent_action"],
                macro_enabled=macro_enabled,
                feedback_enabled=feedback_enabled,
            )
            next_states.append(updated_state)
            history.append(result)
        current_states = next_states

    return current_states, history
