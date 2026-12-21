from typing import TypedDict, Any

class TradingState(TypedDict, total = false):
    ticker: str
    timeframe: str

    market_data: dict
    technical_analysis: dict
    news_analysis:dict
    risk_analysis: dict

    decision: dict

    errors: list[str]
