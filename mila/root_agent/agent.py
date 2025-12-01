import logging

from google.adk.agents import Agent
from google.adk.tools import AgentTool

from mila.calculation_tool.agent import calculation_agent
from mila.notion_space_builder.agent import notion_space_builder_agent
from mila.notion_space_organizer.agent import notion_space_organizer_agent
from mila.notion_todo_list_organizer.agent import notion_todo_list_organizer_agent
from mila.researcher.agent import research_agent
from utils.tool_context import save_user_info, retrieve_user_info, retrieve_all_user_info
from utils.environment import load_environment_variables
from utils.models_configuration import model_gemini_25_flash_lite
from utils.tools import get_current_datetime
import mila.root_agent.prompts as prompts

load_environment_variables()

mila_agent = Agent(
    name=prompts.agent_name,
    model=model_gemini_25_flash_lite,
    description=prompts.agent_description,
    instruction=prompts.agent_instruction,
    tools=[
        AgentTool(research_agent),
        AgentTool(calculation_agent),
        AgentTool(notion_space_builder_agent),
        AgentTool(notion_space_organizer_agent),
        AgentTool(notion_todo_list_organizer_agent),
        save_user_info,
        retrieve_user_info,
        retrieve_all_user_info,
        get_current_datetime
    ]
)

root_agent = mila_agent
logging.info(f"✅ {root_agent.name} defined.")


if __name__ == "__main__":
    import asyncio
    from google.adk.runners import Runner
    from utils.prompts_utils import run_session, get_in_memory_session_runner

    runner = get_in_memory_session_runner(agent=root_agent)

    async def main():
        queries = "My name is Malgo. Hi!"
        await run_session(runner=runner, queries=queries, user_id="my_user", session_name="my_session")

        queries = "Could you tell my name?"
        await run_session(runner=runner, queries=queries, user_id="my_user", session_name="my_session")

        queries = "Calculate mean from 6, 7, 6.8, 65?"
        await run_session(runner=runner, queries=queries, user_id="my_user", session_name="my_session")

    asyncio.run(main())
