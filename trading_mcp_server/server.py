# server.py
from datetime import datetime
from fastmcp import FastMCP
from routes.market_data import setup_market_data_routes
from routes.analysis import setup_analysis_routes


def create_trading_server() -> FastMCP:
    """Создать и настроить MCP-сервер трейдинга."""
    server = FastMCP("Trading Analyzer")

    # Подключаем роуты
    setup_market_data_routes(server)
    setup_analysis_routes(server)

    @server.tool
    def server_info() -> dict:
        return {
            "name": "Trading Analyzer",
            "version": "0.1.0",
            "description": "MCP-сервер для анализа рынка и торговли",
            "capabilities": {
                "tools": ["Маркет-дата", "Технический анализ"],
                "prompts": ["Генерация идей", "Объяснение индикаторов"],
            },
            "created_at": datetime.now().isoformat()
        }

    return server


if __name__ == "__main__":
    trading_server = create_trading_server()
    trading_server.run(transport="http", port=8010, host="0.0.0.0")
