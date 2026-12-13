from openai.types.responses import Response, ResponseInputParam
import uuid
from openai import AsyncOpenAI, AsyncClient
import asyncio, os
from dotenv import load_dotenv
from typing import TypedDict

class AgentInfo(TypedDict):
    agent_id: str
    agent_name: str
    agent_description: str
    message: ResponseInputParam

load_dotenv()
class Agent:
    agnets: list[AgentInfo] = []
    client: AsyncClient
    def __init__(self) -> None:
        if not os.environ.get("OPENCODE_API_KEY"):
            ValueError("Missing OPENCODE_API_KEY") 
        self.client = AsyncOpenAI(
            base_url="https://opencode.ai/zen/v1",
            api_key= os.environ.get("OPENCODE_API_KEY"),
        )

    def register_agent(self, name: str, description: str, message: ResponseInputParam) -> str:
        agent_id = str(uuid.uuid7())
        agent_name = name
        agent_description = description
        self.agnets.append({
            "agent_id": agent_id,
            "agent_name":agent_name,
            "agent_description": agent_description,
            "message": message
        })
        return agent_id

    async def start(self) -> None:
        agent_a = self.agnets[0]
        agent_b = self.agnets[1]
        # send dummy hi to agentA
        agent_a['message'].append({"role": "user", "content": "HI"})
        for i in range(10):        
            first_call = await self.call_client(agent=agent_a, input=agent_a['message'])
            print(f"{agent_a['agent_name']}: {first_call.output_text}\n")
            agent_a['message'].append({"role": "assistant", "content": first_call.output_text})
    
            agent_b['message'].append({"role": "user", "content": first_call.output_text})
            second_call = await self.call_client(agent=agent_b, input=agent_b['message'])
            print(f"{agent_b['agent_name']}: {second_call.output_text}\n")
            agent_b['message'].append({"role": "assistant", "content": second_call.output_text})
            agent_a['message'].append({"role": "user", "content": second_call.output_text})

        pass

    async def call_client(self, agent: AgentInfo, input: ResponseInputParam) -> Response:
        return await self.client.responses.create(
            model="gpt-6-luna",
            instructions=agent['agent_description'],
            input=input
        )
