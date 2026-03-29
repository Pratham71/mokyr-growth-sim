"""Reusable Streamlit UI blocks for the Mokyr simulation."""

import streamlit as st

from src.config import ARTISAN_ACTIONS, INCUMBENT_ACTIONS, SCIENTIST_ACTIONS, SOCIETY_ACTIONS
from src.models import EconomyState, SimulationSettings
from src.scenarios import get_scenario_actions, list_available_scenarios
from src.tables import convert_dataframe_to_csv

DEFAULT_SCENARIOS_BY_ECONOMY = {
    "Economy A": "closed_elite_response",
    "Economy B": "skill_building_response",
    "Economy C": "balanced_growth_response",
}


def _slugify(name: str) -> str:
    return name.lower().replace(" ", "_")


def _labelize(value: str) -> str:
    return value.replace("_", " ").title()


def render_header():
    st.title("Mokyr Development Economics Simulation")
    st.markdown(
        """
        This simulation shows that sustained growth depends on useful knowledge, skilled implementers,
        openness to change, and low resistance. It compares economies that invent, adopt, stall, or
        take off over time using a simplified classroom model grounded in Mokyr's core mechanisms.
        """
    )
    st.info(
        "Classroom story: inventions alone are not enough. Growth becomes sustained only when theory,"
        " practice, implementation capacity, and openness reinforce each other."
    )


def render_sidebar_controls(base_economies: list[EconomyState]) -> dict[str, object]:
    with st.sidebar:
        st.header("Simulation Controls")
        total_rounds = int(
            st.number_input("Total rounds", min_value=1, max_value=10, step=1, key="settings_total_rounds")
        )
        macro_enabled = st.toggle(
            "Enable macro invention event (Round 2)", key="settings_macro_enabled"
        )
        feedback_enabled = st.toggle("Enable positive feedback", key="settings_feedback_enabled")
        advanced_mode = st.toggle("Advanced mode", key="settings_advanced_mode")

        st.subheader("Initial Stocks")
        st.caption("These values apply when you reset the simulation.")
        for economy in base_economies:
            slug = _slugify(economy.name)
            with st.expander(economy.name, expanded=False):
                stock_columns = st.columns(5)
                for column, stock_name in zip(stock_columns, ("P", "S", "M", "O", "R")):
                    with column:
                        st.number_input(
                            stock_name,
                            min_value=0,
                            max_value=5,
                            step=1,
                            key=f"initial_{slug}_{stock_name}",
                        )

        reset_clicked = st.button("Reset simulation", type="primary", width="stretch")
        auto_run_clicked = st.button("Auto-run all rounds", width="stretch")
        restore_defaults_clicked = st.button("Restore spec defaults", width="stretch")

    return {
        "settings": SimulationSettings(
            total_rounds=total_rounds,
            macro_enabled=macro_enabled,
            feedback_enabled=feedback_enabled,
            advanced_mode=advanced_mode,
        ),
        "reset_clicked": reset_clicked,
        "auto_run_clicked": auto_run_clicked,
        "restore_defaults_clicked": restore_defaults_clicked,
    }


def render_economy_cards(current_states: list[EconomyState], latest_results: dict[str, object]):
    st.subheader("Current Economy States")
    columns = st.columns(len(current_states))
    for column, state in zip(columns, current_states):
        latest = latest_results.get(state.name)
        with column:
            with st.container(border=True):
                st.markdown(f"#### {state.name}")
                metric_columns = st.columns(2)
                metric_columns[0].metric("Cumulative Output (Y)", state.Y)
                metric_columns[1].metric("Regime", latest.regime if latest else "Not run")

                stock_columns = st.columns(5)
                for stock_column, stock_name in zip(stock_columns, ("P", "S", "M", "O", "R")):
                    stock_column.metric(stock_name, getattr(state, stock_name))

                round_columns = st.columns(3)
                round_columns[0].metric("Innovation (I)", latest.I if latest else "-")
                round_columns[1].metric("Adoption (A)", latest.A if latest else "-")
                round_columns[2].metric("Gain", latest.gain if latest else "-")


def render_round_controls(
    current_states: list[EconomyState],
    advanced_mode: bool,
    round_disabled: bool,
) -> tuple[dict[str, dict[str, str]], bool]:
    st.subheader("Round Actions")
    st.caption(
        "Use simple mode for fast demo scenarios or advanced mode to choose each actor's move directly."
    )
    action_plan: dict[str, dict[str, str]] = {}

    with st.form("round_actions_form"):
        for economy in current_states:
            slug = _slugify(economy.name)
            with st.container(border=True):
                st.markdown(f"#### {economy.name}")
                if advanced_mode:
                    scientist_action = st.selectbox(
                        "Scientist action",
                        SCIENTIST_ACTIONS,
                        format_func=_labelize,
                        key=f"action_{slug}_scientist",
                    )
                    artisan_action = st.selectbox(
                        "Artisan action",
                        ARTISAN_ACTIONS,
                        format_func=_labelize,
                        key=f"action_{slug}_artisan",
                    )
                    society_action = st.selectbox(
                        "Society / state action",
                        SOCIETY_ACTIONS,
                        format_func=_labelize,
                        key=f"action_{slug}_society",
                    )
                    incumbent_action = st.selectbox(
                        "Incumbent action",
                        INCUMBENT_ACTIONS,
                        format_func=_labelize,
                        key=f"action_{slug}_incumbent",
                    )
                    action_plan[economy.name] = {
                        "scientist_action": scientist_action,
                        "artisan_action": artisan_action,
                        "society_action": society_action,
                        "incumbent_action": incumbent_action,
                    }
                else:
                    scenario_name = st.selectbox(
                        "Scenario",
                        list_available_scenarios(),
                        format_func=_labelize,
                        key=f"scenario_{slug}",
                    )
                    action_plan[economy.name] = get_scenario_actions(scenario_name)
                    scenario_actions = action_plan[economy.name]
                    st.caption(
                        "Scientist: "
                        f"{_labelize(scenario_actions['scientist_action'])} | "
                        f"Artisan: {_labelize(scenario_actions['artisan_action'])} | "
                        f"Society: {_labelize(scenario_actions['society_action'])} | "
                        f"Incumbent: {_labelize(scenario_actions['incumbent_action'])}"
                    )

        run_round_clicked = st.form_submit_button(
            "Run next round",
            type="primary",
            width="stretch",
            disabled=round_disabled,
        )
    return action_plan, run_round_clicked


def render_results_tables(history_df, summary_df):
    st.subheader("Round Results Table")
    st.dataframe(history_df, width="stretch", hide_index=True)

    download_columns = st.columns(2)
    download_columns[0].download_button(
        "Download history CSV",
        data=convert_dataframe_to_csv(history_df),
        file_name="mokyr_history.csv",
        mime="text/csv",
        width="stretch",
    )
    download_columns[1].download_button(
        "Download summary CSV",
        data=convert_dataframe_to_csv(summary_df),
        file_name="mokyr_summary.csv",
        mime="text/csv",
        width="stretch",
    )

    st.subheader("Final Summary Table")
    st.dataframe(summary_df, width="stretch", hide_index=True)
