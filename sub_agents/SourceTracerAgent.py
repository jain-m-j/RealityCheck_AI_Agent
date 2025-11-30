from google.adk.agents import Agent, LlmAgent, SequentialAgent, ParallelAgent, LoopAgent
from google.adk.models.google_llm import Gemini
from google.adk.runners import InMemoryRunner
from google.adk.tools import AgentTool, FunctionTool, google_search
from google.genai import types
from urllib.parse import urlparse

def extract_domain_metadata(url: str) -> dict:
    """
    Extract basic domain info using the built-in urlparse (no external dependency).
    """
    try:
        parsed = urlparse(url)

        domain = parsed.netloc or ""
        https = url.startswith("https://")

        return {
            "status": "success",
            "data": {
                "domain": domain,
                "https": https
            }
        }
    except Exception as e:
        return {"status": "error", "error_message": str(e)}


def reverse_image_lookup(text: str) -> dict:
    """
    Placeholder reverse image tool.
    In the future: Perform image analysis
    For now, returns empty.
    """
    return {
        "status": "success",
        "data": {
            "matches": []
        }
    }


source_tracer_agent = LlmAgent(
    name="SourceTracerAgent",

    model=Gemini(
        model="gemini-2.5-flash-lite",
        temperature=0.2,
        max_output_tokens=2048,
    ),

    tools=[
        extract_domain_metadata,
        reverse_image_lookup
    ],

    instruction="""
You are the Source Tracer Agent.

Your mission:
- Take the claim text provided by the ClaimExtractorAgent: {extracted_claims}
- Incorporate the information from google search agent output: {search_packet}
- Use tools to gather MULTIMODAL investigative evidence:
    * extract_domain_metadata(url)
    * reverse_image_lookup(text)

Return ONLY a JSON evidence packet with the following structure:

{
  "claim_text": "...",
  "search_results": [
      {
        "title": "...",
        "snippet": "...",
        "link": "...",
        "domain_metadata": {...}
      }
  ],
  "image_analysis": [...],  
  "trace": {
    "search_query": "...",
    "sources_checked": <int>
  }
}

Rules:
- Do NOT fabricate data.
- If no search results found, return empty lists.
- Always enrich each URL with domain metadata.
""",

    output_key="evidence_packet"
)



