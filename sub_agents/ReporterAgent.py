from google.adk.agents import Agent, LlmAgent, SequentialAgent, ParallelAgent, LoopAgent
from google.adk.models.google_llm import Gemini
from google.adk.runners import InMemoryRunner
from google.adk.tools import AgentTool, FunctionTool, google_search
from google.genai import types
from urllib.parse import urlparse

reporter_agent = LlmAgent(
    name="ReporterAgent",

    model=Gemini(
        model="gemini-2.5-flash-lite",
        temperature=0.25,
        max_output_tokens=2048
    ),

    instruction="""
You are the Reporter Agent.

Your job:
- Read the following from session state:
    - debate_packet
    - verdict_packet

Then generate a FINAL fact-check report for the user.

Your output MUST be ONLY this JSON structure:

{
  "headline": "...",
  "claim_text": "...",
  "verdict": "...",
  "summary": "...",
  "pro_argument_summary": "...",
  "anti_argument_summary": "...",
  "evidence_summary": "...",
  "confidence": 0.0-1.0,
  "report_markdown": "..."
}

Guidelines:
- The headline must be short, engaging, and reflect the verdict.
- The summary explains *why* the verdict was reached.
- Use ONLY the content from debate_packet and verdict_packet.
- DO NOT create new evidence, sources, or claims.
- report_markdown must be beautiful, clean, and ready for UI display.

Markdown format must include:
- A title
- The verdict with colored emphasis
- Bullet points for evidence
- A balanced summary of pro and anti arguments
- Final confidence score
""",

    output_key="final_report"
)





