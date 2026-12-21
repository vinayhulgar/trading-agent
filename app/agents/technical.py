def technical_agent(state):

    market = state["market_data"]

    price = market["price"]
    previous_close = market["previous_close"]

    change_percent = (
        (price - previous_close) / previous_close) * 100

    analysis = {
        "price_change_percent": round(change_percent,2),
        "trend": "up" if change_percent > 0 else "down" if change_percent < 0 else "neutral",
    }

    return {
        "technical_analysis": analysis
    }