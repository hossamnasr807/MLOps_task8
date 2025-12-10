from autogen_agentchat.agents import AssistantAgent

async def create_writer_agent(model_client):
    return AssistantAgent(
        name="Writer",
        model_client=model_client,
        system_message="""You are a Newsletter Writer.
        Your goal is to write a perfect intro based on the stock data provided.
        
        1. Write the intro.
        2. Wait for feedback from the Critic.
        3. If the Critic provides feedback, rewrite the text to address it.
        4. Do not output "APPROVE" yourself. Only the Critic does that.
        """
    )