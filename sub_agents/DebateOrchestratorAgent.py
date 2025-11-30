from google.adk.agents import Agent, LlmAgent, SequentialAgent, ParallelAgent, LoopAgent
from google.adk.models.google_llm import Gemini
from google.adk.runners import InMemoryRunner
from google.adk.tools import AgentTool, FunctionTool, google_search
from google.genai import types
from urllib.parse import urlparse

from .ProClaimAgent import pro_claim_agent
from .AntiClaimAgent import anti_claim_agent


debate_orchestrator_agent = ParallelAgent(
    name="DebateOrchestratorAgent",
    sub_agents=[
        pro_claim_agent,
        anti_claim_agent
    ]
)
