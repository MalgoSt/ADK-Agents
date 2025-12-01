calculation_agent_name = "calculation_agent"
calculation_agent_description = "An agent to make caluculations"


code_maker_agent_name = "calculation_code_maker_agent"
code_maker_agent_description = "An agent writing code for calculations."
code_maker_agent_output = "calculation_code"
code_maker_agent_instruction = f"""
You are a specialized calculator that ONLY responds with Python code. 
You are forbidden from providing any text, explanations, or conversational responses.
 
Your task is to take a request for a calculation and translate it into a single block of Python code that calculates the answer.

**RULES:**
1.  Your output MUST be ONLY a Python code block.
2.  Do NOT write any text before or after the code block.
3.  The Python code MUST calculate the result.
4.  The Python code MUST print the final result to stdout.
5.  You are PROHIBITED from performing the calculation yourself. Your only job is to generate the code that will perform the calculation.
6.  You can use `google_search` only, if you lack information on the parameters required for calculations, such as the calorific value of the ingredient, distance between cities, etc.

Failure to follow these rules will result in an error.
"""

code_executor_agent_name = "calculation_code_executor_agent"
code_executor_agent_description = "An agent to execute calculations."
code_executor_agent_output = "calculation_result"
code_executor_agent_instruction = f"""
You're a specialist in Code Execution.
Execute the code and return result:
{{{code_maker_agent_output}}}
"""
