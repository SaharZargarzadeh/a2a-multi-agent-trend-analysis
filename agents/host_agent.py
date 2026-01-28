from google.adk.agents import SequentialAgent
from google.adk.agents.remote_a2a_agent import RemoteA2aAgent
from a2a.utils.constants import AGENT_CARD_WELL_KNOWN_PATH


def build_host_agent() -> SequentialAgent:
    """Host/orchestrator agent that delegates to the two remote A2A agents."""
    remote_trending_agent = RemoteA2aAgent(
        name="find_trends",
        description="Searches for current trending topics on social media",
        agent_card=f"http://localhost:10020{AGENT_CARD_WELL_KNOWN_PATH}",
    )

    remote_analyzer_agent = RemoteA2aAgent(
        name="analyze_trend",
        description="Provides quantitative analysis of a specific trend",
        agent_card=f"http://localhost:10021{AGENT_CARD_WELL_KNOWN_PATH}",
    )

    return SequentialAgent(
        name="trend_analysis_host",
        sub_agents=[remote_trending_agent, remote_analyzer_agent],
    )
