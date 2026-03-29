"""Utility helpers for the simulation."""

from src.config import STOCK_MAX, STOCK_MIN


def clamp_stock(value: int) -> int:
    return max(STOCK_MIN, min(STOCK_MAX, int(value)))


def safe_int(value, fallback: int = 0) -> int:
    try:
        return int(value)
    except (TypeError, ValueError):
        return fallback
