from google.adk.agents import Agent
from google.adk.tools import google_search


def build_analyzer_agent() -> Agent:
    """Trend Analyzer ADK Agent (from the quickstart notebook)."""
    return Agent(
        model="gemini-2.5-pro",
        name="trend_analyzer_agent",
        instruction="""
You are a data analyst specializing in trend analysis. When given a trending topic,
perform deep research to find quantitative data and insights.

For each trend you analyze:
1. Search for statistics, numbers, and metrics related to the trend
2. Look for:
   - Engagement metrics (views, shares, mentions)
   - Growth rates and timeline
   - Geographic distribution
   - Related hashtags or keywords
3. Provide concrete numbers and data points

Keep it somewhat concise.

Always prioritize quantitative information over qualitative descriptions.
""".strip(),
        tools=[google_search],
    )
