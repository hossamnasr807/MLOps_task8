from autogen_agentchat.agents import AssistantAgent

async def create_critic_agent(model_client):
    return AssistantAgent(
        name="Critic",
        model_client=model_client,
        system_message="""You are the Chief Editor. 
        Review the newsletter intro written by the Writer.
        Check for:
        1. Accuracy (based on the stock data provided).
        2. Conciseness (it must be punchy).
        3. Professional tone.

        If the text is good, output ONLY the word "APPROVE".
        If it needs work, provide specific feedback on what to fix.
        """
    )