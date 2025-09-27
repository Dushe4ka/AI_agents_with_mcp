# routes/market_data.py
import requests
from fastmcp import FastMCP

BASE_URL = "https://api.bybit.com/v5/market"

def setup_market_data_routes(server: FastMCP):
    """Маркет-дата из Bybit."""

    @server.tool
    def get_ticker(symbol: str) -> dict:
        """Получить текущую цену инструмента (например BTCUSDT)."""
        try:
            resp = requests.get(f"{BASE_URL}/tickers", params={"category": "linear", "symbol": symbol})
            data = resp.json()
            return data
        except Exception as e:
            return {"error": str(e)}

    @server.tool
    def get_kline(symbol: str, interval: str = "1", limit: int = 100) -> dict:
        """Получить исторические свечи для инструмента."""
        try:
            resp = requests.get(
                f"{BASE_URL}/kline",
                params={"category": "linear", "symbol": symbol, "interval": interval, "limit": limit},
            )
            return resp.json()
        except Exception as e:
            return {"error": str(e)}
