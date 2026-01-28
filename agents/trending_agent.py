from google.adk.agents import Agent
from google.adk.tools import google_search


def build_trending_agent() -> Agent:
    """Trending Topics ADK Agent (from the quickstart notebook)."""
    return Agent(
        model="gemini-2.5-pro",
        name="trending_topics_agent",
        instruction="""
You are a social media trends analyst. Your job is to search the web for current trending topics,
particularly from social platforms.

When asked about trends:
1. Search for "trending topics today" or similar queries
2. Extract the top 3 trending topics
3. Return them in a JSON format

Focus on current, real-time trends from the last 24 hours.

You MUST return your response in the following JSON format:
{
  "trends": [
    {"topic": "Topic name", "description": "Brief description (1-2 sentences)", "reason": "Why it's trending"},
    {"topic": "Topic name", "description": "Brief description (1-2 sentences)", "reason": "Why it's trending"},
    {"topic": "Topic name", "description": "Brief description (1-2 sentences)", "reason": "Why it's trending"}
  ]
}

Only return the JSON object, no additional text.
""".strip(),
        tools=[google_search],
    )
