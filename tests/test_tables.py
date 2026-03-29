from src.models import create_default_economies
from src.scenarios import get_scenario_actions
from src.simulation import simulate_all_rounds
from src.tables import build_final_summary_dataframe, build_history_dataframe, convert_dataframe_to_csv


def test_simulate_all_rounds_produces_history_for_each_economy_each_round():
    economies = create_default_economies()
    scenario = get_scenario_actions("balanced_growth_response")
    final_states, history = simulate_all_rounds(
        states=economies,
        total_rounds=5,
        round_actions={economy.name: scenario for economy in economies},
        macro_enabled=True,
        feedback_enabled=True,
    )

    assert len(final_states) == 3
    assert len(history) == 15


def test_build_history_dataframe_returns_expected_columns(history_results):
    history_df = build_history_dataframe(history_results)

    assert list(history_df.columns) == [
        "round",
        "economy",
        "scientist_action",
        "artisan_action",
        "society_action",
        "incumbent_action",
        "P",
        "S",
        "M",
        "O",
        "R",
        "I",
        "A",
        "gain",
        "Y",
        "regime",
    ]


def test_summary_dataframe_contains_final_regime_and_output_columns():
    economies = create_default_economies()
    history_df = build_history_dataframe([])
    summary_df = build_final_summary_dataframe(economies, [])

    assert {"economy", "final_Y", "final_regime"} <= set(summary_df.columns)
    assert history_df.empty


def test_convert_dataframe_to_csv_returns_bytes(history_results):
    history_df = build_history_dataframe(history_results)
    csv_bytes = convert_dataframe_to_csv(history_df)

    assert isinstance(csv_bytes, bytes)
    assert b"economy" in csv_bytes
