"""Low-level actor actions that mutate economy stocks."""

from dataclasses import replace

from src.models import EconomyState
from src.utils import clamp_stock


def _apply_stock_updates(state: EconomyState, **updates: int) -> EconomyState:
    clamped_updates = {field_name: clamp_stock(value) for field_name, value in updates.items()}
    return replace(state, **clamped_updates)


def apply_scientist_action(state: EconomyState, action: str) -> EconomyState:
    if action == "research_science":
        return _apply_stock_updates(state, P=state.P + 1)
    if action == "translate_science":
        return _apply_stock_updates(state, P=state.P + 1, S=state.S + 1)
    raise ValueError(f"Unknown scientist action: {action}")


def apply_artisan_action(state: EconomyState, action: str) -> EconomyState:
    if action == "refine_technique":
        return _apply_stock_updates(state, S=state.S + 1)
    if action == "train_implementers":
        return _apply_stock_updates(state, M=state.M + 1)
    raise ValueError(f"Unknown artisan action: {action}")


def apply_society_action(state: EconomyState, action: str) -> EconomyState:
    if action == "promote_open_exchange":
        return _apply_stock_updates(state, O=state.O + 1)
    if action == "support_technical_training":
        return _apply_stock_updates(state, M=state.M + 1)
    if action == "protect_incumbents":
        return _apply_stock_updates(state, O=state.O - 1, R=state.R + 1)
    raise ValueError(f"Unknown society action: {action}")


def apply_incumbent_action(state: EconomyState, action: str) -> EconomyState:
    if action == "resist_change":
        return _apply_stock_updates(state, R=state.R + 1)
    if action == "adapt_to_change":
        return _apply_stock_updates(state, R=state.R - 1)
    raise ValueError(f"Unknown incumbent action: {action}")
