from agents import Agent,Runner,function_tool,ModelSettings,trace
import rich
from connection import config
from dotenv import load_dotenv
import asyncio

load_dotenv()

@function_tool(name_override="get_country_info",description_override="get country information.",is_enabled=True)
def country_info(info_country:str)->str:
     """
     Get information about a country.
     """
     return f"{info_country} is a beautiful country!"


agent=Agent(
    name="CountryInfoAgent",
    instructions="you are a helpful assistant. your job is to provide information about countries.",
    tools=[country_info],
    model_settings=ModelSettings(
       temperature=0.6,
       max_tokens=1024,
        ),
)
async def main():
    with trace ("Country Info"):
        result= await Runner.run(
            agent,
            "What do you know about Pakistan?",
            run_config=config
            )
        print(result.final_output)
        rich.print(result.new_items)
if __name__ == "__main__":
    asyncio.run(main())