from google.adk.agents import Agent, LlmAgent, SequentialAgent, ParallelAgent, LoopAgent
from google.adk.models.google_llm import Gemini
from google.adk.runners import InMemoryRunner
from google.adk.tools import AgentTool, FunctionTool, google_search
from google.genai import types
from urllib.parse import urlparse


debate_merge_agent = LlmAgent(
    name="DebateMergeAgent",

    model=Gemini(model="gemini-2.5-flash-lite"),

    instruction="""
You are the Debate Merge Agent.

Read from state:
- extracted_claims
- search_packet
- pro_argument
- anti_argument

Merge them into this JSON:

{
  "claim_text": "...",
  "pro_position": {...},
  "anti_position": {...},
  "evidence_context": {
      "search": {...}
  }
}
""",

    output_key="debate_packet"
)




