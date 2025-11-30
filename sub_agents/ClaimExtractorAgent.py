from google.adk.agents import Agent, LlmAgent, SequentialAgent, ParallelAgent, LoopAgent
from google.adk.models.google_llm import Gemini
from google.adk.runners import InMemoryRunner
from google.adk.tools import AgentTool, FunctionTool, google_search
from google.genai import types


retry_config=types.HttpRetryOptions(
    attempts=5,  # Maximum retry attempts
    exp_base=7,  # Delay multiplier
    initial_delay=1,
    http_status_codes=[429, 500, 503, 504], # Retry on these HTTP errors
)

claim_extractor_agent = Agent(
    name="ClaimExtractorAgent",

    model=Gemini(
        model="gemini-2.5-flash-lite",
        temperature=0.1,
        max_output_tokens=2048,
        retry_options=retry_config
    ),

    instruction="""
You are a Claim Extraction Agent.

Your ONLY job:
- Read the viral post text.
- Identify purely factual, verifiable claims.
- Extract each claim as a structured object.

Return your output **ONLY** in this EXACT JSON format:
[
  {
    "subject": "...",
    "predicate": "...",
    "object": "...",
    "confidence": 0.0-1.0
  }
]

Rules:
- A claim must be objective, factual, and verifiable.
- DO NOT return opinions, jokes, emotions, or general statements.
- If there are NO factual claims, return [].
- Confidence must be a float between 0 and 1.
- Keep claims short, and avoid extra explanation.
""",

    output_key="extracted_claims"
)





