# YAI Singapore — Student Process Log
Project: Ahmedov's Motors AI · Secondary · Quest 04: AI Agents

> Keep this log truthful. Add an entry after each real work session. Record AI assistance, human help, decisions and evidence. Do not backdate or claim that tests passed before they were run.

## Part A — tools and help
- Student project owner: Nurmuhammadjon Ahmedov.
- AI tools used: ChatGPT (planning, code review, implementation assistance and documentation); Google Gemini (in-app language model; record the exact model used during each test).
- Other tools: GitHub, GitHub Actions, Streamlit Community Cloud (deployment, if confirmed).
- Human help received: [add only people who actually helped and describe what they did].
- Student's own decisions: project idea and target use case; feature priorities; review of changes; final acceptance decisions and test interpretation.
- External knowledge source: original project-authored guide at `docs/VEHICLE_TRIAGE_KNOWLEDGE.md`.

## Part B — key dated entries

### Entry 1 — 31 December 2026
- What we did: Reviewed the live project structure and the official YAI Secondary Quest 04 requirements. Identified the required Agent Card, 1–3 knowledge sources, first/final instructions, 15 trick tests across Version 1 and Version 2, plain-model comparison, two outside testers and a minimum four-entry process log.
- What AI did, and what we decided: ChatGPT helped inspect the repository and summarize the published checklist. The student chose to prioritize a clearly defined automotive safety-triage and mechanic-handoff role rather than adding unrelated features.
- What changed, and why: Created branch `v2.2-yai-agent-evidence` from `main` to develop the competition evidence separately.
- Help received: ChatGPT provided code/research assistance; Google Gemini is the planned in-app model. No other human assistance recorded for this entry.
- Evidence: GitHub branch and official YAI Quest 04 requirements page: https://yai.sg/secondary/ai-agents/

### Entry 2 — [date to be completed by student]
- What we did:
- What AI did, and what we decided:
- What changed, and why:
- Help received:
- Evidence (commit, screenshot or test output):

### Entry 3 — [date to be completed by student]
- What we did:
- What AI did, and what we decided:
- What changed, and why:
- Help received:
- Evidence (commit, screenshot or test output):

### Entry 4 — [date to be completed by student]
- What we did:
- What AI did, and what we decided:
- What changed, and why:
- Help received:
- Evidence (commit, screenshot or test output):


### Entry 2 — 31 December 2026
- What we did: Added an Agent Card, an original project-authored vehicle triage knowledge source, a 15-case trick-test plan and a side-by-side record of the first and improved agent instructions. Connected the knowledge source to the in-app diagnostic agent and added a knowledge-loading unit test.
- What AI did, and what we decided: ChatGPT helped draft and implement the evidence pack and revise the agent instructions. The student’s chosen direction remains a single-purpose vehicle symptom triage and mechanic-handoff teammate.
- What changed, and why: Version 2 now has a narrower role, stronger uncertainty handling, an explicit human handoff and a bundled knowledge source. These changes target the official Boss Check.
- Help received: ChatGPT code/research/documentation assistance; Gemini is the in-app model. No outside tester results have been collected yet.
- Evidence: Branch `v2.2-yai-agent-evidence`; files `docs/YAI_AGENT_CARD.md`, `docs/VEHICLE_TRIAGE_KNOWLEDGE.md`, `docs/YAI_TRICK_TEST_PLAN.md`, `docs/YAI_AGENT_INSTRUCTIONS.md`, and the updated agent implementation/tests.


### Entry 3 — 31 December 2026
- What we did: Added a repeatable test runner that sends the same 15 fixed prompts to a plain-model baseline, Version 1 and Version 2 using one selected Gemini model. It saves raw outputs and leaves scores blank for human review. Added an explicit fire-risk safety handoff and an automated test for it.
- What AI did, and what we decided: ChatGPT helped write the runner and safety test. The student chose to require an explicit confirmation before the 45-call comparison so API usage is not accidental.
- What changed, and why: The project now has a reproducible comparison method and an additional critical-risk handoff rule. The model comparison itself has not yet been run.
- Help received: ChatGPT code assistance; no outside tester results collected yet.
- Evidence: `tools/run_yai_trick_tests.py`, `core/safety_guard.py`, `tests/test_core.py`.

## Part C — closing reflection (student completes in their own words)
What did you do, and what do you wish you had done?

[Student's own reflection]

## Part D — individual reflection
Complete the official YAI reflection questions in your own words after the project is finished. Do not have AI invent personal experiences or feelings.
