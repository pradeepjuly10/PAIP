def get_index_price(symbol):

    data = {
        "^NSEI": {"price": 25450, "change": 125, "pct": 0.49},
        "^NSEBANK": {"price": 57250, "change": 315, "pct": 0.55},
        "^BSESN": {"price": 83450, "change": 420, "pct": 0.51},
    }

    return data.get(symbol)