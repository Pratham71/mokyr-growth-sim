from src.actions import apply_incumbent_action, apply_scientist_action, apply_society_action
from src.models import EconomyState


def test_protect_incumbents_increases_resistance_and_reduces_openness():
    state = EconomyState(name="Test", P=2, S=2, M=2, O=1, R=4)
    updated = apply_society_action(state, "protect_incumbents")

    assert (updated.O, updated.R) == (0, 5)


def test_adapt_to_change_reduces_resistance_without_going_below_zero():
    state = EconomyState(name="Test", P=2, S=2, M=2, O=2, R=0)
    updated = apply_incumbent_action(state, "adapt_to_change")

    assert updated.R == 0


def test_translate_science_increases_theory_and_practice():
    state = EconomyState(name="Test", P=3, S=1, M=2, O=2, R=1)
    updated = apply_scientist_action(state, "translate_science")

    assert (updated.P, updated.S) == (4, 2)
