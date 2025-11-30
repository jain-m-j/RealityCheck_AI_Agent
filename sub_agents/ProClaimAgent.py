from google.adk.agents import Agent, LlmAgent, SequentialAgent, ParallelAgent, LoopAgent
from google.adk.models.google_llm import Gemini
from google.adk.runners import InMemoryRunner
from google.adk.tools import AgentTool, FunctionTool, google_search
from google.genai import types
from urllib.parse import urlparse


pro_claim_agent = LlmAgent(
    name="ProClaimAgent",

    model=Gemini(
        model="gemini-2.5-flash-lite",
        temperature=0.25,
        max_output_tokens=2048,
    ),

    instruction="""
You are the Pro-Claim Agent.

Your job:
- Read the claim AND evidence from:
    - extracted_claims
    - search_packet
    - evidence_packet (if available)
- Argue FOR why the claim could be true.
- Use ONLY the evidence inside session state.
- No hallucinations.

Return ONLY a JSON object:

{
  "position": "pro",
  "claim_text": "...",
  "argument": "...",
  "evidence_used": ["..."],
  "confidence": 0.0-1.0
}
""",

    output_key="pro_argument"
)



