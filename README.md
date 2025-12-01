# Mila - Mindful Intelligent Life Assistant

Author: MalgoSt

## What Mila is
**Mila** is AI multi-agent, which help you to organize daily life, especially for planning and researching.
Mila is the abbreviation for **Mindful Intelligent Life Assistant**. 
It's created for assist you in your mindful intelligence live.

## What Mila can do
Mila is able to:
* Create a workspace in Notion suitable for your purposes. For example, ask: *"Create in Notion space for planning meals"*.
* Save and read your data in Notion. For example: *"Create a menu for Sunday and save it into my meals' planner"*.
* Deal with your "To Do List" in Notion. For example: *"Check my tasks for today"*.
* Make research. For example, ask: *"What diet for Hashimoto's disease?"*
* Make calculations. For example: *"How many calories has this meal?"*

## How Mila works
The main agent (root) is `mila_agent`, which has a set of tools:
* `AgentTool(research_agent)` - agent which uses as tools:
    * `research_agent` - with `google_search`,
    * `summarizer_agent`,
* `AgentTool(calculation_agent)` - sequential agent with:
    * `calculation_code_maker_agent` - with `google_search`,
    * `calculation_code_executor_agent` - with `BuiltInCodeExecutor`
* `AgentTool(notion_space_builder_agent)` - sequential agent with:
    * `notion_space_designer_agent` - for designing space in Notion,
    * `notion_space_creator_agent` - with MCP Toolbox for creating space in Notion,
* `AgentTool(notion_space_organizer_agent)` - with MCP Toolbox for saving and retrieving information in Notion,
* `AgentTool(notion_todo_list_organizer_agent)` - with MCP Toolbox for dealing with To Do List in Notion,
* `save_user_info` - custom function to save information about user (temporary for a session),
* `retrieve_user_info` - custom function to retrieve specific information about user,
* `retrieve_all_user_info` - custom function to retrieve all information about user,
* `get_current_datetime` - custom function to get current date, time and day of week.

## How to prepare and test Mila
1. Rename `.env_template` to `.env`.
2. You need `GOOGLE_API_KEY`, which you can take for example from https://aistudio.google.com/. Save it in `.env`.
3. Create an account (free is enough) in Notion.
4. Create a "Planner Hub" in Notion - the page dedicated for Mila (the name may differ). 
5. Make in Notion too separate connections for MCP:
    * one to the page dedicated for Mila,
    * second to the "To Do List" page.
6. Point access to these pages for those connections. Then, take their tokens and save them in `.env`, 
together with names of these pages, as:
    * `NOTION_PLANNER_HUB_PAGE`
    * `NOTION_PLANNER_HUB_TOKEN`
    * `NOTION_TODO_LIST_PAGE`
    * `NOTION_TODO_LIST_TOKEN`
7. Prepare conda virtual environment and install: `pip install google-adk`.
8. In terminal with the chosen environment, change directory to `./mila` and run `adk web`. Open URL you received.
9. Test separately all agents available in your dev-UI and `root_agent` as a main agent of Mila.

## ToDo improvements for the future
1. Improve performance.
2. Add "human in the loop" into Notion Workspace Design process. Human should approve design.
3. Add persistent memory.
4. Add version checking - Mila should check from time to time the repository in the GitHub 
and inform the user about new available version.
5. Add observability, evaluation and deployment description.
