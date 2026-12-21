def market_data_agent(state):

    ticker = state["ticker"]

    # simulated data for development

    market_data = {
        "ticker":   ticker,
        "price":    100.0,
        "volume":   1000,
        "previous_close": 99.0,
        "source":  "simulated"
    }

    return {
        "market_data": market_data
    }