# from google.adk.agents.llm_agent import Agent

# root_agent = Agent(
#     model='gemini-3.5-flash',
#     name='root_agent',
#     description='A helpful assistant for user questions.',
#     instruction='Answer user questions to the best of your knowledge',
# )
import os
from dotenv import load_dotenv
from google.adk.agents import Agent
from google.adk.models.lite_llm import LiteLlm

load_dotenv()

root_agent = Agent(
    name="root_agent",

    model=LiteLlm(
        model="openai/gemini-3.8-flash",
        api_base="https://api.euron.one/api/v1/euri",
        api_key=os.getenv("GOOGLE_API_KEY"),
    ),

    description="A helpful Gemini-powered assistant.",

    instruction="You are a helpful assistant. Answer questions clearly."
)
