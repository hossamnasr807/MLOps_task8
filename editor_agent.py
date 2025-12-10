from autogen_agentchat.agents import AssistantAgent

async def create_editor_agent(client):
    return AssistantAgent(
        name="Editor",
        model_client=client,
        system_message="""You are an editor. 
        Based on the stock price report provided, write a concise newsletter introduction that captures the key trends and information."""
    )
