from google.adk.agents.llm_agent import Agent
from google.adk.models.lite_llm import LiteLlm
from google.adk.tools.google_search_tool import google_search
from dotenv import load_dotenv
import os

load_dotenv()

root_agent = Agent(
    model=LiteLlm(
            model="openai/gemini-3.8-flash",
            api_base="https://api.euron.one/api/v1/euri",
            api_key=os.getenv("GOOGLE_API_KEY"),
        ),
    name='root_agent',
    description='A helpful assistant that can search the web.',
    instruction=("""Answer user questions to the best of your knowledge.
Use search when you need current information or need to verify facts."""),
    tools = [google_search]
)

