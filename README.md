# Ahmedov's Motors AI

An AI-assisted automotive information and preliminary troubleshooting app built with Streamlit and Google Gemini.

> **Important:** This project is an educational support tool, not a certified diagnostic device or a substitute for an inspection by a qualified mechanic. AI-generated outputs can be incomplete or incorrect. Never use this app to decide whether a vehicle with a safety-critical fault is safe to drive.

## Current project scope

The application is designed to accept vehicle symptoms and supported media inputs and provide an AI-generated preliminary explanation. The repository also contains modules for safety checks, illustrative environmental calculations, and PDF report generation.

Capabilities depend on the configured API key, model availability, and the current implementation. The app does not claim to read live vehicle telemetry unless a real telemetry device and integration are separately implemented and verified.

## Safety principles

- Treat brake, steering, fuel-system, fire, and severe overheating concerns as safety-critical.
- Do not attempt a road test when a serious safety fault is suspected.
- Stop using the vehicle when it may be unsafe, move to a safe location if needed, and seek help from a qualified mechanic or trusted adult.
- AI suggestions are not repair instructions and must not replace professional inspection.
- Environmental and repair-cost figures are not provided as verified measurements; reliable estimates require confirmed faults and measured vehicle data.

## Run locally

1. Install Python 3.10 or later.
2. Create and activate a virtual environment.
3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Create a local `.env` file and add your Gemini API key:

   ```env
   GEMINI_API_KEY=your_api_key_here
   GEMINI_MODEL=your_verified_model_id
   ```

5. Start the app:

   ```bash
   streamlit run app.py
   ```

Do not commit API keys, passwords, or other secrets to GitHub.

## Main files

- `app.py` — Streamlit user interface and application flow.
- `core/agent_brain.py` — AI request and response logic.
- `core/safety_guard.py` — input safety checks.
- `core/eco_calculator.py` — illustrative environmental calculations.
- `core/report_maker.py` — PDF report generation.

## Configuration and dependencies

Install the packages listed in `requirements.txt`. The AI features require a valid Gemini API key and an available supported model. Model names and API behavior can change; verify them against the current provider documentation before deployment.

## Limitations

- AI-generated fault explanations are preliminary and may be wrong.
- Uploaded audio or images may not contain enough evidence to identify a fault.
- Repair-cost, fuel-use, and emissions figures are not currently measured or verified by this app.
- Language coverage and PDF font support may vary by environment.
- This repository should be tested on desktop and mobile layouts before public release.


## YAI Singapore Quest 04 — AI Agents evidence pack

The competition-focused agent is scoped as a **Vehicle Symptom Triage & Mechanic Handoff Agent**. Its job is to help a person describe a vehicle concern safely; it does not certify a diagnosis or approve driving/repairs.

Evidence and development records:
- `docs/YAI_AGENT_CARD.md` — role, tone, hard boundaries, human handoff and known weakness.
- `docs/VEHICLE_TRIAGE_KNOWLEDGE.md` — original project-authored knowledge source loaded into the agent's system instructions.
- `docs/YAI_AGENT_INSTRUCTIONS.md` — Version 1 and Version 2 instructions side by side.
- `docs/YAI_TRICK_TEST_PLAN.md` — 15 fixed trick tests, baseline/V1/V2 score table and two outside-tester records.
- `tools/run_yai_trick_tests.py` — optional 45-call runner for the same 15 prompts against a plain baseline, V1 and V2. It requires a local Gemini API key and explicit `--confirm-45-calls`; it saves raw outputs but does not score them.
- `docs/YAI_PROCESS_LOG.md` — dated student process log; the student must complete future entries and reflections truthfully.
- `docs/YAI_PROJECT_INTRO.md` — nine-part project introduction and submission checklist.
- `docs/YAI_FINALIST_TALK.md` — seven-minute finalist talk and Q&A rehearsal plan.
- `docs/YAI_PROBE_PROTOCOL.md` — evidence worksheet for organiser probe questions.
- `docs/YAI_FAMILY_BOSS_BATTLE.md` — family and two outside-tester evidence worksheets.

**Testing status:** automated code tests are separate from the competition's live model trick tests. The 15-case scoreboard must remain blank until the plain baseline, V1 and V2 have actually been tested with the same model and the outputs have been reviewed. Two people outside the team must also try their own prompts. Do not present planned tests as completed results.

To run the model comparison locally, set `GEMINI_API_KEY` in a local `.env` file and the explicitly selected `GEMINI_MODEL`, then run `python tools/run_yai_trick_tests.py --confirm-45-calls`. This makes 45 API calls. Review the outputs manually and enter scores in the test plan. Never commit `.env` or the generated results if they contain private data.

## Project status

This repository is under active development. A feature should be described as working only after it has been tested in the deployed application. No certification, professional mechanic endorsement, or competition award is claimed.
