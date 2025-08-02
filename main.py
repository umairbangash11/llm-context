import asyncio
import os
from dotenv import load_dotenv
from agents import Agent, Runner, OpenAIChatCompletionsModel, RunContextWrapper, function_tool
from agents.run import RunConfig
from dataclasses import dataclass
from openai import AsyncOpenAI
from agents import enable_verbose_stdout_logging
from pydantic import BaseModel
import asyncio
from dataclasses import dataclass
enable_verbose_stdout_logging()
load_dotenv()

gemini_api_key = os.getenv("GEMINI_API_KEY")
if not gemini_api_key:
    raise ValueError("GEMINI_API_KEY not found in environment variables")

# Initialize Gemini client and model
external_client = AsyncOpenAI(
    api_key=gemini_api_key,
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
)

model = OpenAIChatCompletionsModel(
    openai_client=external_client,
    model="gemini-2.5-flash",
)

config = RunConfig(
    model=model,
    model_provider=external_client,
    tracing_disabled=False,
)

class MyContext(BaseModel):
    user_name: str
    age: int
    
def dynamic_instructions(ctx: RunContextWrapper[MyContext], agent) -> str:
    return f"The user's name is {ctx.context.user_name} and the age is {ctx.context.age}."

agent = Agent(
    name="PersonalAssistant",
    instructions=dynamic_instructions
)

context = MyContext(user_name="Ali", age=12)

async def main():
    result = await Runner.run(agent,
                             input="what is the user's name and tell me the age of user?",
                            context=context,
                            run_config=config)
    print(result.final_output)

if __name__ == "__main__":
    asyncio.run(main())
