import asyncio
import os

from dotenv import load_dotenv
import uvicorn

from a2a.types import AgentCapabilities, AgentCard, AgentSkill, TransportProtocol

from agents.trending_agent import build_trending_agent
from agents.analyzer_agent import build_analyzer_agent
from agents.host_agent import build_host_agent
from server.a2a_server import create_agent_a2a_server


def build_agent_cards():
    trending_agent_card = AgentCard(
        name="Trending Topics Agent",
        url="http://localhost:10020",
        description="Searches the web for current trending topics from social media",
        version="1.0",
        capabilities=AgentCapabilities(streaming=True),
        default_input_modes=["text/plain"],
        default_output_modes=["text/plain"],
        preferred_transport=TransportProtocol.jsonrpc,
        skills=[
            AgentSkill(
                id="find_trends",
                name="Find Trending Topics",
                description="Searches for current trending topics on social media",
                tags=["trends", "social media", "twitter", "current events"],
                examples=[
                    "What's trending today?",
                    "Show me current Twitter trends",
                    "What are people talking about on social media?",
                ],
            )
        ],
    )

    analyzer_agent_card = AgentCard(
        name="Trend Analyzer Agent",
        url="http://localhost:10021",
        description="Performs deep analysis of trends with quantitative data",
        version="1.0",
        capabilities=AgentCapabilities(streaming=True),
        default_input_modes=["text/plain"],
        default_output_modes=["text/plain"],
        preferred_transport=TransportProtocol.jsonrpc,
        skills=[
            AgentSkill(
                id="analyze_trend",
                name="Analyze Trend",
                description="Provides quantitative analysis of a specific trend",
                tags=["analysis", "data", "metrics", "statistics"],
                examples=[
                    "Analyze the #ClimateChange trend",
                    "Get metrics for the Taylor Swift trend",
                    "Provide data analysis for AI adoption trend",
                ],
            )
        ],
    )

    host_agent_card = AgentCard(
        name="Trend Analysis Host",
        url="http://localhost:10022",
        description="Orchestrates trend discovery and analysis using specialized agents",
        version="1.0",
        capabilities=AgentCapabilities(streaming=True),
        default_input_modes=["text/plain"],
        default_output_modes=["application/json"],
        preferred_transport=TransportProtocol.jsonrpc,
        skills=[
            AgentSkill(
                id="comprehensive_trend_analysis",
                name="Comprehensive Trend Analysis",
                description="Finds trending topics and provides analysis of a selected trend",
                tags=["trends", "analysis", "orchestration", "insights"],
                examples=[
                    "Analyze current trends",
                    "What's trending and why is it important?",
                    "Give me a comprehensive trend report",
                ],
            )
        ],
    )

    return trending_agent_card, analyzer_agent_card, host_agent_card


async def run_agent_server(agent, agent_card, port: int) -> None:
    app = create_agent_a2a_server(agent, agent_card)

    config = uvicorn.Config(
        app.build(),
        host="127.0.0.1",
        port=port,
        log_level="info",
        loop="none",
    )
    server = uvicorn.Server(config)
    await server.serve()


async def main() -> None:
    load_dotenv()

    needed = ["GOOGLE_GENAI_USE_VERTEXAI", "GOOGLE_CLOUD_PROJECT", "GOOGLE_CLOUD_LOCATION"]
    missing = [k for k in needed if not os.environ.get(k)]
    if missing:
        raise RuntimeError(
            f"Missing env vars: {missing}. Copy .env.example -> .env and fill values."
        )

    trending_agent = build_trending_agent()
    analyzer_agent = build_analyzer_agent()
    host_agent = build_host_agent()

    trending_card, analyzer_card, host_card = build_agent_cards()

    tasks = [
        asyncio.create_task(run_agent_server(trending_agent, trending_card, 10020)),
        asyncio.create_task(run_agent_server(analyzer_agent, analyzer_card, 10021)),
        asyncio.create_task(run_agent_server(host_agent, host_card, 10022)),
    ]

    await asyncio.sleep(2)
    print("✅ All A2A agent servers started:")
    print("   - Trending Agent: http://127.0.0.1:10020")
    print("   - Analyzer Agent: http://127.0.0.1:10021")
    print("   - Host Agent:     http://127.0.0.1:10022")

    await asyncio.gather(*tasks)


if __name__ == "__main__":
    asyncio.run(main())
