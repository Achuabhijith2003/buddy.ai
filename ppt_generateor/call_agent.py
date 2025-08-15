import uuid
import asyncio

from dotenv import load_dotenv
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.genai import types
from requests import session
# ...existing code...
# from agent.ppt_agent.sub_agent.ppt_agent import ppt_agent
from ppt_generateor.sub_agent.manage import ppt_created_manage_agent
# ...existing code...

load_dotenv()


# Create a new session service to store state
session_service_stateful = InMemorySessionService()

initial_state = {
    'topic': '',
    'title': [],
    'content': [],
}

# Create a NEW session
APP_NAME = "buddy"
USER_ID = "buddy"
SESSION_ID = str(uuid.uuid4())

# ...existing code...


async def create_sections():
    stateful_session = await session_service_stateful.create_session(
        app_name=APP_NAME,
        user_id=USER_ID,
        session_id=SESSION_ID,
        state=initial_state,
    )
    print("CREATED NEW SESSION:")
    print(f"\tSession ID: {SESSION_ID}")


async def class_agent(userPrompt):
    

    runner = Runner(
        agent=ppt_created_manage_agent,
        app_name=APP_NAME,
        session_service=session_service_stateful,
    )
    print("==== Subagent ====")
    print(f"subagent {ppt_created_manage_agent.name} is running...")

    new_message = types.Content(
        role="user", parts=[types.Part(text=userPrompt)]
    )

    for event in runner.run(
        user_id=USER_ID,
        session_id=SESSION_ID,
        new_message=new_message,
    ):
        if event.is_final_response():
            if event.content and event.content.parts:
                print(f"Final Response: {event.content.parts[0].text}")

    print("==== Session Event Exploration ====")
    session = await session_service_stateful.get_session(
        app_name=APP_NAME, user_id=USER_ID, session_id=SESSION_ID
    )

    # Log final Session state
    print("=== Final Session State ===")
    for key, value in session.state.items():
        print(f"{key}: {value}")