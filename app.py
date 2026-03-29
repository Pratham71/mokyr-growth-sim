"""Streamlit entrypoint for the Mokyr development economics simulation."""

from collections.abc import MutableMapping
from dataclasses import replace

import streamlit as st

from src.charts import (
    plot_capability_institutions,
    plot_cumulative_output,
    plot_final_comparison,
    plot_innovation_adoption,
    plot_knowledge_evolution,
)
from src.models import EconomyState, SimulationSettings, create_default_economies
from src.simulation import simulate_round
from src.tables import build_final_summary_dataframe, build_history_dataframe
from src.ui import (
    DEFAULT_SCENARIOS_BY_ECONOMY,
    render_economy_cards,
    render_header,
    render_results_tables,
    render_round_controls,
    render_sidebar_controls,
)


def _slugify(name: str) -> str:
    return name.lower().replace(" ", "_")


def _clone_economies(economies: list[EconomyState]) -> list[EconomyState]:
    return [replace(economy) for economy in economies]


def _build_sidebar_widget_defaults(
    economies: list[EconomyState], settings: SimulationSettings
) -> dict[str, object]:
    defaults: dict[str, object] = {
        "settings_total_rounds": settings.total_rounds,
        "settings_macro_enabled": settings.macro_enabled,
        "settings_feedback_enabled": settings.feedback_enabled,
        "settings_advanced_mode": settings.advanced_mode,
    }

    for economy in economies:
        slug = _slugify(economy.name)
        for stock_name in ("P", "S", "M", "O", "R"):
            key = f"initial_{slug}_{stock_name}"
            defaults[key] = getattr(economy, stock_name)
    return defaults


def _build_round_action_widget_defaults(economies: list[EconomyState]) -> dict[str, object]:
    defaults: dict[str, object] = {}
    for economy in economies:
        slug = _slugify(economy.name)
        scenario_name = DEFAULT_SCENARIOS_BY_ECONOMY.get(economy.name, "balanced_growth_response")
        defaults[f"scenario_{slug}"] = scenario_name

        scenario_actions = {
            "Economy A": {
                "scientist": "research_science",
                "artisan": "refine_technique",
                "society": "protect_incumbents",
                "incumbent": "resist_change",
            },
            "Economy B": {
                "scientist": "translate_science",
                "artisan": "train_implementers",
                "society": "support_technical_training",
                "incumbent": "adapt_to_change",
            },
            "Economy C": {
                "scientist": "translate_science",
                "artisan": "train_implementers",
                "society": "promote_open_exchange",
                "incumbent": "adapt_to_change",
            },
        }[economy.name]

        for actor, action_name in scenario_actions.items():
            defaults[f"action_{slug}_{actor}"] = action_name
    return defaults


def _seed_widget_defaults(
    session_state: MutableMapping[str, object], defaults: dict[str, object], overwrite: bool = False
):
    for key, value in defaults.items():
        if overwrite or key not in session_state:
            session_state[key] = value


def _restore_spec_defaults(session_state: MutableMapping[str, object]):
    default_economies = create_default_economies()
    default_settings = SimulationSettings()
    _seed_widget_defaults(
        session_state,
        _build_sidebar_widget_defaults(default_economies, default_settings),
        overwrite=True,
    )
    _seed_widget_defaults(
        session_state,
        _build_round_action_widget_defaults(default_economies),
        overwrite=True,
    )
    session_state["initial_economies"] = _clone_economies(default_economies)
    session_state["economy_states"] = _clone_economies(default_economies)
    session_state["history"] = []
    session_state["current_round"] = 0


def _initialize_session_state():
    if st.session_state.get("simulation_initialized"):
        return

    default_economies = create_default_economies()
    default_settings = SimulationSettings()
    st.session_state.initial_economies = _clone_economies(default_economies)
    st.session_state.economy_states = _clone_economies(default_economies)
    st.session_state.history = []
    st.session_state.current_round = 0
    st.session_state.simulation_initialized = True

    _seed_widget_defaults(
        st.session_state,
        _build_sidebar_widget_defaults(default_economies, default_settings),
    )
    _seed_widget_defaults(
        st.session_state,
        _build_round_action_widget_defaults(default_economies),
    )


def _build_initial_economies_from_sidebar() -> list[EconomyState]:
    economies = []
    for default_economy in create_default_economies():
        slug = _slugify(default_economy.name)
        economies.append(
            EconomyState(
                name=default_economy.name,
                P=int(st.session_state[f"initial_{slug}_P"]),
                S=int(st.session_state[f"initial_{slug}_S"]),
                M=int(st.session_state[f"initial_{slug}_M"]),
                O=int(st.session_state[f"initial_{slug}_O"]),
                R=int(st.session_state[f"initial_{slug}_R"]),
                Y=0,
            )
        )
    return economies


def _reset_simulation(initial_economies: list[EconomyState]):
    st.session_state.initial_economies = _clone_economies(initial_economies)
    st.session_state.economy_states = _clone_economies(initial_economies)
    st.session_state.history = []
    st.session_state.current_round = 0


def _latest_results_map():
    latest_results = {}
    for result in st.session_state.history:
        latest_results[result.economy] = result
    return latest_results


def _run_single_round(action_plan: dict[str, dict[str, str]], settings: SimulationSettings):
    next_round = st.session_state.current_round + 1
    updated_states = []
    round_results = []
    for state in st.session_state.economy_states:
        bundle = action_plan[state.name]
        updated_state, result = simulate_round(
            state=state,
            round_num=next_round,
            scientist_action=bundle["scientist_action"],
            artisan_action=bundle["artisan_action"],
            society_action=bundle["society_action"],
            incumbent_action=bundle["incumbent_action"],
            macro_enabled=settings.macro_enabled,
            feedback_enabled=settings.feedback_enabled,
        )
        updated_states.append(updated_state)
        round_results.append(result)

    st.session_state.economy_states = updated_states
    st.session_state.history.extend(round_results)
    st.session_state.current_round = next_round


def _auto_run_remaining_rounds(action_plan: dict[str, dict[str, str]], settings: SimulationSettings):
    while st.session_state.current_round < settings.total_rounds:
        _run_single_round(action_plan, settings)


def main():
    st.set_page_config(page_title="Mokyr Simulation", layout="wide")
    _initialize_session_state()
    if st.session_state.pop("pending_restore_defaults", False):
        _restore_spec_defaults(st.session_state)

    render_header()
    sidebar_state = render_sidebar_controls(st.session_state.initial_economies)
    settings = sidebar_state["settings"]

    if sidebar_state["restore_defaults_clicked"]:
        st.session_state["pending_restore_defaults"] = True
        st.rerun()

    proposed_initial_economies = _build_initial_economies_from_sidebar()
    if sidebar_state["reset_clicked"]:
        _reset_simulation(proposed_initial_economies)
        st.rerun()

    rounds_completed = st.session_state.current_round
    rounds_remaining = max(settings.total_rounds - rounds_completed, 0)
    status_columns = st.columns(3)
    status_columns[0].metric("Rounds Completed", rounds_completed)
    status_columns[1].metric("Rounds Remaining", rounds_remaining)
    status_columns[2].metric(
        "Current Mode", "Advanced" if settings.advanced_mode else "Scenario"
    )

    latest_results = _latest_results_map()
    render_economy_cards(st.session_state.economy_states, latest_results)
    action_plan, run_round_clicked = render_round_controls(
        current_states=st.session_state.economy_states,
        advanced_mode=settings.advanced_mode,
        round_disabled=rounds_completed >= settings.total_rounds,
    )

    if run_round_clicked and rounds_completed < settings.total_rounds:
        _run_single_round(action_plan, settings)
        st.rerun()

    if sidebar_state["auto_run_clicked"] and rounds_completed < settings.total_rounds:
        _auto_run_remaining_rounds(action_plan, settings)
        st.rerun()

    if rounds_completed >= settings.total_rounds:
        st.success("The simulation has reached the configured round limit. Reset to run another experiment.")

    history_df = build_history_dataframe(st.session_state.history)
    summary_df = build_final_summary_dataframe(st.session_state.economy_states, st.session_state.history)

    st.subheader("Charts")
    st.pyplot(plot_cumulative_output(history_df), width="stretch")

    focus_economy = st.selectbox(
        "Focus economy for detailed charts",
        [economy.name for economy in st.session_state.economy_states],
        key="focus_economy",
    )
    chart_columns = st.columns(2)
    chart_columns[0].pyplot(plot_knowledge_evolution(history_df, focus_economy), width="stretch")
    chart_columns[1].pyplot(plot_capability_institutions(history_df, focus_economy), width="stretch")

    detail_columns = st.columns(2)
    detail_columns[0].pyplot(plot_innovation_adoption(history_df, focus_economy), width="stretch")
    detail_columns[1].pyplot(plot_final_comparison(summary_df), width="stretch")

    render_results_tables(history_df, summary_df)


if __name__ == "__main__":
    main()
