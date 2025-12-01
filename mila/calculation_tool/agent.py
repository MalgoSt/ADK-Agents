import logging

from google.adk.agents import LlmAgent, SequentialAgent
from google.adk.code_executors import BuiltInCodeExecutor
from google.adk.tools import google_search

from utils.environment import load_environment_variables
from utils.models_configuration import model_gemini_25_flash_lite
from utils.prompts_utils import simple_debugging
import mila.calculation_tool.prompts as prompts

load_environment_variables()


calculation_code_maker_agent = LlmAgent(
    name=prompts.code_maker_agent_name,
    description=prompts.code_maker_agent_description,
    model=model_gemini_25_flash_lite,
    instruction=prompts.code_maker_agent_instruction,
    tools=[google_search],
    output_key=prompts.code_maker_agent_output
)

calculation_code_executor_agent = LlmAgent(
    name=prompts.code_executor_agent_name,
    description=prompts.code_executor_agent_description,
    model=model_gemini_25_flash_lite,
    instruction=prompts.code_executor_agent_instruction,
    code_executor=BuiltInCodeExecutor(),
    output_key=prompts.code_executor_agent_output
)

calculation_agent = SequentialAgent(
    name=prompts.calculation_agent_name,
    description=prompts.calculation_agent_description,
    sub_agents=[
        calculation_code_maker_agent,
        calculation_code_executor_agent
    ]
)

root_agent = calculation_agent
logging.info(f"✅ {root_agent.name} defined.")


if __name__ == "__main__":
    import asyncio

    # query = "We have a table [9.8, 6.87, 5.9]. Calculate mean and standard deviation. Standardize the numbers."
    query = "How many calories has a 100g of salmon with 6 spoons of oil olive, a glass of rice with 3 medium carrots?"
    asyncio.run(simple_debugging(
        agent=root_agent,
        query=query)
    )
