async def get_stock_price(ticker: str) -> str:
    prices = {
        "AI": "150.50", 
        "TSLA": "250.00", 
        "AAPL": "220.75",
    }
    price = prices.get(ticker.upper())
    if price:
        return f"The current price of {ticker.upper()} is ${price}."
    return "No data available for the requested stock."
