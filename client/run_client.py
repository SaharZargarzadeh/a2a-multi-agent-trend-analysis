import asyncio
from client.a2a_client import A2ASimpleClient


async def main():
    a2a_client = A2ASimpleClient()

    result = await a2a_client.create_task(
        "http://localhost:10022",
        "Find the most relevant trends on the web today, pick one of the top trends, "
        "and give me a complete analysis with quantitative data.",
    )
    print(result)


if __name__ == "__main__":
    asyncio.run(main())
