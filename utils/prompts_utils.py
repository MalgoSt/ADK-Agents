from uuid import uuid1

from google.adk.agents import BaseAgent
from google.adk.runners import InMemoryRunner, Runner
from google.adk.sessions import Session, InMemorySessionService, DatabaseSessionService
from google.genai import types


def get_in_memory_session_runner(
        agent: BaseAgent,
        app_name: str = None
) -> Runner:
    """
    For running session using InMemorySessionService, which stores conversations in RAM (temporary).
    It allows to requery agent in the same session then before (if session_name is the same).
    """
    app_name = app_name if app_name else f"app_{agent.name}"

    session_service = InMemorySessionService()
    runner = Runner(
        agent=agent,
        app_name=app_name,
        session_service=session_service
    )
    return runner


def get_in_database_session_runner(
        agent: BaseAgent,
        db_url: str,
        app_name: str = None
) -> Runner:
    """
    For running session using DatabaseSessionService, which stores conversations in database (persistently).
    It allows to requery agent in the same session then before (if session_name is the same).
    """
    app_name = app_name if app_name else f"app_{agent.name}"

    session_service = DatabaseSessionService(db_url=db_url)
    runner = Runner(
        agent=agent,
        app_name=app_name,
        session_service=session_service
    )
    return runner


async def run_session(
        runner: Runner,
        queries: list[str] | str,
        user_id: str,
        session_name: str = "default"
):
    """
    Runner should be created using get_in_memory_session_runner() or get_in_database_session_runner()
    """
    print(f"\n ### Session: {session_name}")

    app_name = runner.app_name
    user_id = user_id if user_id else f"user_{uuid1()}"

    # Attempt to create a new session or retrieve an existing one
    try:
        session = await runner.session_service.create_session(
            app_name=app_name, user_id=user_id, session_id=session_name
        )
    except:
        session = await runner.session_service.get_session(
            app_name=app_name, user_id=user_id, session_id=session_name
        )

    if queries:
        queries = queries if isinstance(queries, list) else [queries]
        # Process each query in the list sequentially
        for query in queries:
            await run_prompt(runner=runner,
                             session=session,
                             user_id=user_id,
                             query=query)
    else:
        print("No queries!")


async def run_prompt(
        runner: Runner,
        session: Session,
        user_id: str,
        query: str
):
    """
    Run agent asynchronously, and iterate through the response
    """
    content = types.Content(
        role='user',
        parts=[types.Part(text=query)]  # or types.Part.from_text(text=...)
    )
    print('** User:', content.model_dump(exclude_none=True))
    async for event in runner.run_async(
            user_id=user_id,
            session_id=session.id,
            new_message=content
    ):
        if event.content and event.content.parts and event.content.parts[0].text:
            # Filter out empty or "None" responses before printing
            if (
                    event.content.parts[0].text != "None"
                    and event.content.parts[0].text
            ):
                print(f'** {event.author}: {event.content.parts[0].text}')


async def simple_session_testing(
        agent: BaseAgent,
        queries: list[str] | str,
        app_name: str = None,
        user_id: str = None
):
    """
    Test agent using InMemoryRunner and a simple session
    """
    app_name = app_name if app_name else f"app_{agent.name}"
    user_id = user_id if user_id else f"user_{uuid1()}"
    queries = queries if isinstance(queries, list) else [queries]

    runner = InMemoryRunner(
        agent=agent,
        app_name=app_name
    )
    session = await runner.session_service.create_session(
        app_name=app_name,
        user_id=user_id
    )

    for query in queries:
        await run_prompt(session=session,
                         runner=runner,
                         user_id=user_id,
                         query=query)


async def simple_debugging(
        agent: BaseAgent,
        query: str,
        app_name: str = None
):
    """
    Test agent using run_debug()
    """
    app_name = app_name if app_name else f"app_{agent.name}"
    runner = InMemoryRunner(
        agent=agent,
        app_name=app_name
    )
    await runner.run_debug(query)
