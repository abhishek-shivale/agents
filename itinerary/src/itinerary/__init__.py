import asyncio
from itinerary.agnet import generate

def main() -> None:
    itinerary = asyncio.run(generate(source="mumbai", destination="tokyo"))
    print(itinerary.model_dump_json(indent=2))