import asyncio
from autogen_agentchat.teams import RoundRobinGroupChat
from autogen_agentchat.conditions import TextMentionTermination
from autogen_agentchat.ui import Console

# Import our modular agents
from config import get_model_client
from reporter_agent import create_reporter_agent
from writer_agent import create_writer_agent
from critic_agent import create_critic_agent

async def main():
    client = get_model_client()

    # --- TEAM 1: Data Gathering ---
    print("\n=== STEP 1: GATHERING DATA ===")
    reporter = await create_reporter_agent(client)
    
    # We use a single agent team here (or you could add a helper)
    data_team = RoundRobinGroupChat(
        participants=[reporter],
        termination_condition=TextMentionTermination("TERMINATE")
    )
    
    # Run Team 1 and capture the result
    data_task = "Get stock data for AI, TSLA, and AAPL."
    data_result = await data_team.run(task=data_task)
    
    # Extract the last message (the stock data) to pass to the next team
    gathered_data = data_result.messages[-1].content
    print(f"\n[System] Data passed to Editorial Team:\n{gathered_data}")

    # --- TEAM 2: Editorial (Reflection) ---
    print("\n=== STEP 2: EDITORIAL REFINEMENT ===")
    writer = await create_writer_agent(client)
    critic = await create_critic_agent(client)

    # The Editorial team loops until the Critic says "APPROVE"
    editorial_team = RoundRobinGroupChat(
        participants=[writer, critic],
        termination_condition=TextMentionTermination("APPROVE")
    )

    # Create the prompt for Team 2 using the data from Team 1
    writing_task = f"""
    Here is the raw data: 
    {gathered_data}
    
    Write a high-quality newsletter intro. Critic, review the work until it is perfect.
    """

    # Run Team 2
    await Console(editorial_team.run_stream(task=writing_task))

if __name__ == "__main__":
    asyncio.run(main())