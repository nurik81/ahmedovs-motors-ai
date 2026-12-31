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

## Project status

This repository is under active development. A feature should be described as working only after it has been tested in the deployed application. No certification, professional mechanic endorsement, or competition award is claimed.
