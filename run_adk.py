from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.adk.types import Content, Part
from google.adk.agents.llm_agent import LlmAgent

# 1. Imports the root_agent defined in agent.py
from agent import root_agent 

# 2. ADK Components Setup
APP_NAME = "agrisnap_app"
USER_ID = "farmer_user"
SESSION_ID = "diagnosis_session"

session_service = InMemorySessionService()
runner = Runner(
    agent=root_agent,
    app_name=APP_NAME,
    session_service=session_service
)

# This part needs to be replaced by the Streamlit/ADK web interface 
# for deployment, but we must first confirm the ADK agent works.

print("ADK Runner and Session configured. Agent is ready to accept queries.")
print("------------------------------------------------------------------")
# For a hackathon test, you would run this and then use the ADK CLI:
# adk run agent.py