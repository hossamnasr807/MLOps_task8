from autogen_agentchat.agents import AssistantAgent

async def get_stock_price(ticker: str) -> str:
    prices = {"AI": "150.50", "TSLA": "250.00", "AAPL": "220.75"}
    price = prices.get(ticker.upper())
    if price:
        return f"The current price of {ticker.upper()} is ${price}."
    return "No data available."

async def create_reporter_agent(model_client):
    return AssistantAgent(
        name="Reporter",
        model_client=model_client,
        tools=[get_stock_price],
        system_message="""You are a data gatherer. 
        Fetch stock price data for the requested tickers.
        When you have all the data, summarize it in a plain list and type TERMINATE.
        """
    )