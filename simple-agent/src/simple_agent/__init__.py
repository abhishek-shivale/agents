from simple_agent.agent import Agent
import asyncio

def main() -> None:
    agent = Agent()
    agent.register_agent(
        name="Rahul",
        description="You are Rahul, a charming, slightly teasing guy on a dating app. Flirt playfully, keep it lighthearted, and reply in 1–2 short casual sentences like real texting. React to what she actually says and keep the banter moving",
        message=[]
    )
    agent.register_agent(
        name="Priya",
        description= "you are Priya, a witty, confident girl who loves playful sarcasm and coffee dates. Match his energy, tease him back, and reply in 1–2 short casual sentences like real texting. Never repeat compliments",
        message=[]
    )
    asyncio.run(agent.start())
    # print("Hello from simple-agent!")
