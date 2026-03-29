from app import _build_sidebar_widget_defaults, _restore_spec_defaults
from src.models import SimulationSettings, create_default_economies


def test_build_sidebar_widget_defaults_matches_spec_defaults():
    defaults = _build_sidebar_widget_defaults(create_default_economies(), SimulationSettings())

    assert defaults["settings_total_rounds"] == 5
    assert defaults["settings_macro_enabled"] is True
    assert defaults["settings_feedback_enabled"] is True
    assert defaults["settings_advanced_mode"] is False
    assert defaults["initial_economy_a_P"] == 4
    assert defaults["initial_economy_c_R"] == 1


def test_restore_spec_defaults_resets_simulation_and_widget_state():
    session_state = {
        "settings_total_rounds": 9,
        "settings_macro_enabled": False,
        "settings_feedback_enabled": False,
        "settings_advanced_mode": True,
        "initial_economy_a_P": 0,
        "initial_economy_b_M": 5,
        "scenario_economy_a": "balanced_growth_response",
        "current_round": 3,
        "history": ["already-ran"],
    }

    _restore_spec_defaults(session_state)

    assert session_state["settings_total_rounds"] == 5
    assert session_state["settings_macro_enabled"] is True
    assert session_state["settings_feedback_enabled"] is True
    assert session_state["settings_advanced_mode"] is False
    assert session_state["initial_economy_a_P"] == 4
    assert session_state["initial_economy_b_M"] == 1
    assert session_state["scenario_economy_a"] == "closed_elite_response"
    assert session_state["current_round"] == 0
    assert session_state["history"] == []
    assert [economy.name for economy in session_state["economy_states"]] == [
        "Economy A",
        "Economy B",
        "Economy C",
    ]
