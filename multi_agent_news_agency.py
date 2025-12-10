import asyncio
from autogen_agentchat.agents import AssistantAgent
from autogen_agentchat.teams import RoundRobinGroupChat
from autogen_agentchat.conditions import TextMentionTermination
from autogen_agentchat.messages import TextMessage

# Tool function to simulate fetching stock prices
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

async def main():
    # Set up the reporter agent to use the tool
    reporter = AssistantAgent(
        name="Reporter",
        model_client=get_model_client("ollama"),
        tools=[get_stock_price],  # Assign the tool here
        system_message="""You are a reporter. 
        Fetch live stock price data using the tool provided. 
        Once fetched, provide the details to the editorial team for further processing."""
    )
    
    # The Editorial Agent
    editor = AssistantAgent(
        name="Editor",
        model_client=get_model_client("ollama"),
        system_message="""You are an editor. 
        Based on the stock price report provided, write a concise newsletter introduction that captures the key trends and information."""
    )

    # Create a team and define a termination condition
    team = RoundRobinGroupChat(
        participants=[reporter, editor],
        termination_condition=TextMentionTermination("TERMINATE")
    )

    # Task for the agents to perform
    task = "Get stock data for AI, TSLA, and AAPL and write a newsletter intro."

    # Run the team
    async for event in team.run_stream(task=task):
        if isinstance(event, TextMessage):
            print(f"\n>>> [{event.source}]:\n{event.content}")

if __name__ == "__main__":
    asyncio.run(main())
