from openai.types.chat import ChatCompletionMessageParam
import asyncio
import json
import os
import random
from typing import Literal

from openai import AsyncOpenAI
from pydantic import BaseModel, ConfigDict, Field, ValidationError, model_validator
from dotenv import load_dotenv



class DailyPlan(BaseModel):
    model_config = ConfigDict(extra="forbid")
    day: int = Field(ge=1, description="Daily plan added days greater than 1")
    activities: list[str] = Field(min_length=1)

class TravelItinerary(BaseModel):
    model_config = ConfigDict(extra="forbid")
    destination: str
    trip_duration_days: int = Field(ge=1, le=14)
    budget_category: Literal["budget", "mid-range", "luxury"]
    top_attractions: list[str] = Field(min_length=1)
    daily_plan: list[DailyPlan]

    @model_validator(mode="after")
    def check_days(self):
        expected = list(range(1, self.trip_duration_days + 1))
        if [d.day for d in self.daily_plan] != expected:
            raise ValueError(f"daily_plan days must be {expected}")
        return self


SYSTEM_PROMPT = (
    "Reply with ONE JSON object only, no markdown. It must match this JSON Schema: "
    + json.dumps(TravelItinerary.model_json_schema())
)
MODEL = "gpt-6-luna"

load_dotenv()
client = AsyncOpenAI(
    api_key=os.environ["OPENCODE_API_KEY"],
    base_url="https://opencode.ai/zen/v1",
    timeout=60,
    max_retries=3,
)

def parse(text: str) -> TravelItinerary:
    start, end = text.find("{"), text.rfind("}")
    return TravelItinerary.model_validate_json(text[start : end + 1])

async def generate(source: str, destination: str, max_attempts: int = 3) -> TravelItinerary:
    messages: list[ChatCompletionMessageParam] = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": f"Plan a 3-7 day trip from {source} to {destination}."},
    ]
    for attempt in range(1, max_attempts + 1):
        response = await client.chat.completions.create(
            model=MODEL, messages=messages, max_tokens=2000
        )
        raw = response.choices[0].message.content or ""
        try:
            return parse(raw)
        except ValidationError as err:
            print(f"{source}->{destination}: attempt {attempt} invalid")
            messages += [
                {"role": "assistant", "content": raw},
                {"role": "user", "content": f"Invalid: {err}. Return corrected JSON only."},
            ]
    raise RuntimeError(f"{source}->{destination}: no valid itinerary")

