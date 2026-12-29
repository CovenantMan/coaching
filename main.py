import asyncio
from pathlib import Path

from mistralai import agents

INSTRUCTIONS = Path(__file__).with_name("instructions.md").read_text(encoding="utf-8")

agent = agents.Agent(
    model="mistral-large-latest",
    name="trainingsberater",
    description="Persönlicher Trainingsberater für lauforientiertes Hybridtraining, Ausdauerentwicklung und Marathonvorbereitung.",
    instructions=INSTRUCTIONS,
)


async def main() -> None:
    result = await agent.run("Hallo! Wie unterstützt du mich als Trainingsberater?")
    print(result.text)


if __name__ == "__main__":
    asyncio.run(main())
