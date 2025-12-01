import logging
import os

from google.adk.agents import Agent

from utils.environment import load_environment_variables
from utils.mcp_toolsets import get_notion_mcp_agent
from utils.models_configuration import model_gemini_25_pro
import mila.notion_space_organizer.prompts as prompts

load_environment_variables()
NOTION_TOKEN = os.getenv("NOTION_PLANNER_HUB_TOKEN")

notion_mcp_toolset = get_notion_mcp_agent(NOTION_TOKEN)

notion_space_organizer_agent = Agent(
    name=prompts.space_organizer_agent_name,
    model=model_gemini_25_pro,
    description=prompts.space_organizer_agent_description,
    instruction=prompts.space_organizer_agent_instruction,
    tools=[notion_mcp_toolset]
)

root_agent = notion_space_organizer_agent
logging.info(f"✅ {root_agent.name} defined.")


if __name__ == "__main__":
    import asyncio
    from utils.prompts_utils import run_session, get_in_memory_session_runner

    runner = get_in_memory_session_runner(agent=root_agent)

    async def main():
        query = "Make list of my favourite books and save 'Sapiens' and 'Homo Deus' of Yuval Noah Harrari on it"
        await run_session(runner=runner, queries=query, user_id="my_user", session_name="my_session")

    asyncio.run(main())
