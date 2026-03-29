from src.models import EconomyState
from src.simulation import (
    calculate_adoption_score,
    calculate_growth_gain,
    calculate_innovation_score,
    classify_regime,
    simulate_round,
)


def test_calculate_innovation_score_uses_complementarity_and_mechanics():
    state = EconomyState(name="Test", P=4, S=2, M=3, O=2, R=1)

    assert calculate_innovation_score(state, round_num=1, macro_enabled=False) == 5


def test_round_two_macro_shock_adds_two_but_caps_at_ten():
    state = EconomyState(name="Test", P=5, S=5, M=5, O=3, R=1)

    assert calculate_innovation_score(state, round_num=2, macro_enabled=True) == 10


def test_adoption_score_subtracts_resistance_from_innovation_and_openness():
    state = EconomyState(name="Test", P=4, S=4, M=3, O=2, R=5)

    assert calculate_adoption_score(state, innovation_score=7) == 4


def test_growth_gain_thresholds_match_spec():
    assert calculate_growth_gain(3) == 0
    assert calculate_growth_gain(4) == 1
    assert calculate_growth_gain(8) == 2
    assert calculate_growth_gain(12) == 3


def test_classify_regime_matches_growth_bucket():
    assert classify_regime(0) == "Stagnation"
    assert classify_regime(1) == "Weak Growth"
    assert classify_regime(2) == "Acceleration"
    assert classify_regime(3) == "Takeoff"


def test_simulate_round_applies_actions_then_feedback_and_records_result():
    state = EconomyState(name="Economy C", P=4, S=4, M=4, O=4, R=1)

    updated_state, result = simulate_round(
        state=state,
        round_num=2,
        scientist_action="translate_science",
        artisan_action="train_implementers",
        society_action="promote_open_exchange",
        incumbent_action="adapt_to_change",
        macro_enabled=True,
        feedback_enabled=True,
    )

    assert result.gain >= 2
    assert result.regime in {"Acceleration", "Takeoff"}
    assert updated_state.Y == result.Y
    assert updated_state.P >= result.P
    assert updated_state.S >= result.S
