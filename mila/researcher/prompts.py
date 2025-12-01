# research_agent
researcher_name = "ResearchAgent"
researcher_description = "An agent to research"
researcher_output = "research_findings"
researcher_instruction = f"""
You are a specialized research agent. Your only job is to use the
google_search tool to find 2-3 pieces of relevant information on the given topic and present the findings with citations.
"""


# summarizer_agent
summarizer_name = "SummarizerAgent"
summarizer_description = "An agent to summarize the text it receives"
summarizer_output = "final_summary"
summarizer_prompt = f"""
Read the provided research findings: {{{researcher_output}}}
Create a concise summary as a bulleted list with 3-5 key points.
"""


# research coordinator
research_coordinator_name = "ResearchCoordinator"
research_coordinator_prompt = f"""
You are a research coordinator. Your goal is to answer the user's query by orchestrating a workflow.
1. First, you MUST call the `{researcher_name}` tool to find relevant information on the topic provided by the user.
2. Next, after receiving the research findings, you MUST call the `{summarizer_name}` tool to create a concise summary.
3. Finally, present the final summary clearly to the user as your response.
"""

