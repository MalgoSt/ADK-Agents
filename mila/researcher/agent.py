import logging

from google.adk.agents import Agent
from google.adk.tools import google_search, AgentTool

from utils.environment import load_environment_variables
from utils.models_configuration import model_gemini_25_flash_lite
from utils.prompts_utils import simple_session_testing
import mila.researcher.prompts as prompts

load_environment_variables()


# Research Agent: Its job is to use the google_search tool and present findings.
research_agent = Agent(
    name=prompts.researcher_name,
    model=model_gemini_25_flash_lite,
    instruction=prompts.researcher_instruction,
    tools=[google_search],
    output_key=prompts.researcher_output
)

# Summarizer Agent: Its job is to summarize the text it receives.
summarizer_agent = Agent(
    name=prompts.summarizer_name,
    model=model_gemini_25_flash_lite,
    instruction=prompts.summarizer_prompt,
    output_key=prompts.summarizer_output
)

# ResearchCoordinator: Orchestrates the workflow by calling the sub-agents as tools.
research_coordinator_agent = Agent(
    name=prompts.research_coordinator_name,
    model=model_gemini_25_flash_lite,
    instruction=prompts.research_coordinator_prompt,
    tools=[AgentTool(research_agent), AgentTool(summarizer_agent)],
)

root_agent = research_coordinator_agent
logging.info(f"✅ {root_agent.name} defined.")


if __name__ == "__main__":
    import asyncio

    queries = [
        "Who is a president of Poland?"
    ]
    asyncio.run(simple_session_testing(
        agent=root_agent,
        queries=queries)
    )
