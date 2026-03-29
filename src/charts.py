"""Matplotlib chart helpers for the simulation."""

import matplotlib.pyplot as plt
import pandas as pd


def _empty_figure(message: str):
    figure, axis = plt.subplots(figsize=(8, 4))
    axis.text(0.5, 0.5, message, ha="center", va="center")
    axis.axis("off")
    return figure


def plot_cumulative_output(history_df: pd.DataFrame):
    if history_df.empty:
        return _empty_figure("Run the simulation to see cumulative output.")

    figure, axis = plt.subplots(figsize=(8, 4))
    for economy, economy_df in history_df.groupby("economy"):
        axis.plot(economy_df["round"], economy_df["Y"], marker="o", label=economy)
    axis.set_title("Cumulative Output Over Rounds")
    axis.set_xlabel("Round")
    axis.set_ylabel("Cumulative Output (Y)")
    axis.legend()
    axis.grid(alpha=0.25)
    return figure


def plot_knowledge_evolution(history_df: pd.DataFrame, economy_name: str):
    economy_df = history_df.loc[history_df["economy"] == economy_name]
    if economy_df.empty:
        return _empty_figure("No knowledge history available for the selected economy.")

    figure, axis = plt.subplots(figsize=(8, 4))
    axis.plot(economy_df["round"], economy_df["P"], marker="o", label="P")
    axis.plot(economy_df["round"], economy_df["S"], marker="o", label="S")
    axis.set_title(f"Knowledge Evolution: {economy_name}")
    axis.set_xlabel("Round")
    axis.set_ylabel("Stock Level")
    axis.legend()
    axis.grid(alpha=0.25)
    return figure


def plot_capability_institutions(history_df: pd.DataFrame, economy_name: str):
    economy_df = history_df.loc[history_df["economy"] == economy_name]
    if economy_df.empty:
        return _empty_figure("No capability or institution history available.")

    figure, axis = plt.subplots(figsize=(8, 4))
    for column in ("M", "O", "R"):
        axis.plot(economy_df["round"], economy_df[column], marker="o", label=column)
    axis.set_title(f"Capability and Institutions: {economy_name}")
    axis.set_xlabel("Round")
    axis.set_ylabel("Stock Level")
    axis.legend()
    axis.grid(alpha=0.25)
    return figure


def plot_innovation_adoption(history_df: pd.DataFrame, economy_name: str):
    economy_df = history_df.loc[history_df["economy"] == economy_name]
    if economy_df.empty:
        return _empty_figure("No innovation or adoption history available.")

    figure, axis = plt.subplots(figsize=(8, 4))
    axis.plot(economy_df["round"], economy_df["I"], marker="o", label="Innovation (I)")
    axis.plot(economy_df["round"], economy_df["A"], marker="o", label="Adoption (A)")
    axis.set_title(f"Innovation and Adoption: {economy_name}")
    axis.set_xlabel("Round")
    axis.set_ylabel("Score")
    axis.legend()
    axis.grid(alpha=0.25)
    return figure


def plot_final_comparison(summary_df: pd.DataFrame):
    if summary_df.empty:
        return _empty_figure("No final summary available yet.")

    plot_df = summary_df.set_index("economy")[["final_P", "final_S", "final_M", "final_O", "final_R", "final_Y"]]
    figure, axis = plt.subplots(figsize=(10, 5))
    plot_df.plot(kind="bar", ax=axis)
    axis.set_title("Final Economy Comparison")
    axis.set_xlabel("Economy")
    axis.set_ylabel("Final Score")
    axis.legend(loc="upper left", ncols=3)
    axis.grid(axis="y", alpha=0.25)
    figure.tight_layout()
    return figure
