from google.adk.agents import Agent, LlmAgent, SequentialAgent, ParallelAgent, LoopAgent
from google.adk.models.google_llm import Gemini
from google.adk.runners import InMemoryRunner
from google.adk.tools import AgentTool, FunctionTool, google_search
from google.genai import types

from .sub_agents.ClaimExtractorAgent import claim_extractor_agent
from .sub_agents.SourceTracerAgent import source_tracer_agent
from .sub_agents.SourceTracerSearchAgent import source_tracer_search_agent
from .sub_agents.ProClaimAgent import pro_claim_agent
from .sub_agents.AntiClaimAgent import anti_claim_agent
from .sub_agents.DebateMergeAgent import debate_merge_agent
from .sub_agents.DebateOrchestratorAgent import debate_orchestrator_agent
from .sub_agents.VerdictAgent import verdict_agent
from .sub_agents.ReporterAgent import reporter_agent

root_agent = SequentialAgent(
    name="RealityCheckRootAgent",

    sub_agents=[
        claim_extractor_agent,      # 1. Extract factual claims
        source_tracer_search_agent,
        source_tracer_agent,        # 2. Search + evidence gathering
        debate_orchestrator_agent,  # 3. Parallel: Pro + Anti arguments
        debate_merge_agent,         # 4. Merge Pro & Anti into debate_packet
        verdict_agent,              # 5. Judge the claim: true/false/misleading/unverified
        reporter_agent              # 6. Produce final markdown + structured report
    ]
)
