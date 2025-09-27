# routes/analysis.py
import numpy as np
from fastmcp import FastMCP


def setup_analysis_routes(server: FastMCP):
    """Технический анализ."""

    @server.tool
    def moving_average(prices: list[float], window: int = 14) -> dict:
        """Простая скользящая средняя (SMA)."""
        if len(prices) < window:
            return {"error": "Недостаточно данных"}

        sma = np.convolve(prices, np.ones(window) / window, mode="valid").tolist()
        return {
            "window": window,
            "input_length": len(prices),
            "sma": sma,
        }

    @server.tool
    def rsi(prices: list[float], period: int = 14) -> dict:
        """Индекс относительной силы (RSI)."""
        if len(prices) <= period:
            return {"error": "Недостаточно данных"}

        deltas = np.diff(prices)
        gains = deltas[deltas > 0].sum() / period
        losses = -deltas[deltas < 0].sum() / period
        rs = gains / losses if losses != 0 else float("inf")
        rsi = 100 - (100 / (1 + rs))

        return {
            "period": period,
            "last_rsi": rsi,
        }
