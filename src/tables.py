"""DataFrame and CSV helpers for simulation output."""

import pandas as pd

from src.models import EconomyState, RoundResult

HISTORY_COLUMNS = [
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


def build_history_dataframe(history: list[RoundResult]) -> pd.DataFrame:
    rows = [
        {
            "round": result.round_num,
            "economy": result.economy,
            "scientist_action": result.scientist_action,
            "artisan_action": result.artisan_action,
            "society_action": result.society_action,
            "incumbent_action": result.incumbent_action,
            "P": result.P,
            "S": result.S,
            "M": result.M,
            "O": result.O,
            "R": result.R,
            "I": result.I,
            "A": result.A,
            "gain": result.gain,
            "Y": result.Y,
            "regime": result.regime,
        }
        for result in history
    ]
    return pd.DataFrame(rows, columns=HISTORY_COLUMNS)


def build_final_summary_dataframe(states: list[EconomyState], history: list[RoundResult]) -> pd.DataFrame:
    final_regimes = {result.economy: result.regime for result in history}
    rows = [
        {
            "economy": state.name,
            "final_P": state.P,
            "final_S": state.S,
            "final_M": state.M,
            "final_O": state.O,
            "final_R": state.R,
            "final_Y": state.Y,
            "final_regime": final_regimes.get(state.name, "Not simulated"),
        }
        for state in states
    ]
    return pd.DataFrame(rows)


def convert_dataframe_to_csv(df: pd.DataFrame) -> bytes:
    return df.to_csv(index=False).encode("utf-8")
