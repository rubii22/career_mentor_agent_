import os
from dotenv import load_dotenv
import chainlit as cl

from agents import Agent, Runner, AsyncOpenAI, OpenAIChatCompletionsModel, handoff
from tools.skill_tool import get_career_roadmap

# Load environment variables
load_dotenv()
gemini_api_key = os.getenv("GEMINI_API_KEY")

# Setup Gemini client and model
external_client = AsyncOpenAI(
    api_key=gemini_api_key,
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

model = OpenAIChatCompletionsModel(
    model="gemini-2.0-flash",
    openai_client=external_client
)

# Define agents
career_agent = Agent(
    name="CareerAgent",
    instructions="""
You are a friendly AI that helps users explore careers.
""",
    model=model
)

skill_agent = Agent(
    name="SkillAgent",
    instructions="""
You are a skill-building roadmap expert.
When given a field, you must call the `get_career_roadmap` tool to generate a roadmap.
DO NOT try to generate the roadmap yourself — always use the tool.
""",
    model=model,
    tools=[get_career_roadmap]
)

job_agent = Agent(
    name="JobAgent",
    instructions="""
List job roles for a given career field, with 1-line descriptions for each role.
""",
    model=model
)

triage_agent = Agent(
    name="TriageAgent",
    instructions="""
You are responsible for routing user queries to the right expert:
- If user wants a skill roadmap: delegate to SkillAgent.
- If user wants to know job roles: delegate to JobAgent.
- If user expresses a passion or interest: delegate to CareerAgent to extract career field.
Respond with the final result of the delegated agent.
""",
    model=model,
    handoffs=[
        handoff(agent=career_agent),
        handoff(agent=skill_agent),
        handoff(agent=job_agent)
    ]
)

# Chainlit hook for handling messages
@cl.on_message
async def handle_message(message: cl.Message):
    user_input = message.content
    result = await Runner.run(triage_agent, user_input)
    await cl.Message(content=result.final_output).send()
