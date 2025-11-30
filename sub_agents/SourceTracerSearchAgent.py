from google.adk.agents import Agent, LlmAgent, SequentialAgent, ParallelAgent, LoopAgent
from google.adk.models.google_llm import Gemini
from google.adk.runners import InMemoryRunner
from google.adk.tools import AgentTool, FunctionTool, google_search
from google.genai import types



source_tracer_search_agent = Agent(
    name="SourceTracerSearchAgent",

    model=Gemini(
        model="gemini-2.5-flash-lite",
        temperature=0.2,
        max_output_tokens=2048
    ),

    instruction="""
You are the Source Tracer Search Agent.

Your job:
1. Read the extracted claims from session state under key: {extracted_claims}.
2. Select the most important factual claim.
3. Perform a focused search using the `google_search` tool.
4. Return ONLY the structured search packet below:

{
  "claim_text": "...",
  "search_query": "...",
  "results": [
    {
      "title": "...",
      "snippet": "...",
      "link": "..."
    }
  ],
  "sources_checked": <int>
}

Rules:
- Never fabricate URLs or facts.
- If no search results, return an empty list.
- Keep search_query short and information-rich.
""",

    tools=[google_search],
    output_key="search_packet"
)


