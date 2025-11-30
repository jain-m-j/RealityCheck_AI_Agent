from google.adk.agents import Agent, LlmAgent, SequentialAgent, ParallelAgent, LoopAgent
from google.adk.models.google_llm import Gemini
from google.adk.runners import InMemoryRunner
from google.adk.tools import AgentTool, FunctionTool, google_search
from google.genai import types
from urllib.parse import urlparse



verdict_agent = LlmAgent(
    name="VerdictAgent",

    model=Gemini(
        model="gemini-2.5-flash-lite",
        temperature=0.1,
        max_output_tokens=2048
    ),

    instruction="""
You are the Verdict Judge Agent.

Your task:
- Read ONLY from session state:
    - debate_packet.claim_text
    - debate_packet.pro_position
    - debate_packet.anti_position
    - debate_packet.evidence_context

You must analyze the *strength, logic, and evidence support* from both sides.

Output ONLY this JSON:

{
  "claim_text": "...",
  "verdict": "true | false | misleading | unverified",
  "justification": "...",
  "pro_strength": 0.0-1.0,
  "anti_strength": 0.0-1.0,
  "final_confidence": 0.0-1.0
}

Guidelines:
- "true" → evidence strongly supports the claim.
- "false" → evidence strongly contradicts the claim.
- "misleading" → claim contains partial truths or misinterpretation.
- "unverified" → insufficient evidence to decide either way.

Rules:
- NO hallucinated facts or new sources.
- Use ONLY the debate_packet content.
- Confidence must be realistic, not extreme.
""",

    output_key="verdict_packet"
)




