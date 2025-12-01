# RealityCheck AI Agent
## 🧠 Overview

RealityCheck AI is an end-to-end fact-checking and misinformation-analysis system built using Google’s ADK (Agent Development Kit) and Gemini models.
This project is designed as part of a 5-Day Google × Kaggle AI Agents Intensive Course, extended into a full capstone micro-service style AI system.

The goal is simple:
➡️ Take a viral claim or social media post
➡️ Automatically analyze it using multiple AI agents
➡️ Produce a structured, transparent fact-checking report

This project demonstrates:

Agent orchestration (Sequential + Parallel agents)

Tool-based reasoning (search, domain analysis, evidence extraction)

Multi-agent debate

LLM-based verdict generation

Markdown reporting

Structured JSON outputs for downstream systems

## 🏗️ Architecture Summary

Your system is composed of 6 cooperating agents, each responsible for a clear, isolated task.

1️⃣ ClaimExtractorAgent

Extracts factual, verifiable claims from the user’s text input.
Output: List of structured claims {subject, predicate, object, confidence}.

2️⃣ SourceTracerAgent

Investigates each claim by performing:

Focused Google searches

Domain metadata extraction

Optional image analysis
Outputs a structured evidence packet.

3️⃣ DebateOrchestratorAgent (Parallel)

Runs two agents in parallel:

ProClaimAgent → arguments supporting the claim

AntiClaimAgent → arguments against the claim
This produces independent pro/anti reasoning streams.

4️⃣ DebateMergeAgent

Merges both argument streams into a single unified debate packet.

5️⃣ VerdictAgent

Analyzes:

Claims

Evidence

Pro/Anti arguments
Produces:

A final verdict (true, false, misleading, unverified)

A short reasoning summary

Confidence score

6️⃣ ReporterAgent

Generates a polished fact-checking report in Markdown & JSON format, including:

Extracted claims

Evidence summary

Debate summary

Verdict

Final human-readable explanation

## 🔗 Pipeline Flow
User Input
    ↓
ClaimExtractorAgent
    ↓
SourceTracerAgent
    ↓
DebateOrchestratorAgent (Parallel Pro / Anti)
    ↓
DebateMergeAgent
    ↓
VerdictAgent
    ↓
ReporterAgent
    ↓
Final Output (Report + JSON Packet)

🧬 Key Features
✔️ Modular, microservice-style agents

Each agent is independently testable, replaceable, and follows single-responsibility principles.

✔️ Real reasoning + evidence

The system doesn't hallucinate data; it gathers evidence with tools like:

google_search

Domain metadata parsers

Reverse image lookup stubs (replaceable later)

✔️ Debate-style multi-agent reasoning

Inspired by adversarial truth discovery.
The system uses two conflicting agents to reach a more balanced decision.

✔️ Transparent final verdict

Final output includes:

What was considered

Why the verdict was reached

Evidence summary

Confidence score

✔️ Uses ADK Orchestration

SequentialAgent: linear pipeline

ParallelAgent: simultaneous pro/anti analysis

LlmAgent with tools for search & structured reasoning

## 📦 Who This Project is For

This project is ideal for:

AI engineers learning multi-agent systems

Students completing their Kaggle/Google capstone

Developers exploring fact-checking and reasoning agents

Anyone wanting a blueprint for production-grade agent pipelines

🚀 How to Run

Example:

uv run adk web

🏁 Conclusion

RealityCheck AI is a full-fledged, multi-agent fact-checking system demonstrating:

Structured agent pipelines

Tool-driven reasoning

Parallel multi-agent debate

Final verdict classification

Clean, auditable output
