# YAI Singapore — Student Process Log
Project: Ahmedov's Motors AI · Secondary / Challenger World · Quest 04: AI Agents

> Keep this log truthful and chronological. Do not backdate. Record AI assistance, human help, decisions and evidence. Add future entries only after the work actually happens.

## Introduction
I am building Ahmedov's Motors AI as a vehicle-symptom triage and mechanic-handoff teammate. I chose this topic because I study automotive maintenance and repair and want to explore how AI can help drivers and beginner workshop learners describe vehicle concerns more clearly without pretending to replace a qualified mechanic.

## Tools and help
- Student project owner: Nurmuhammadjon Ahmedov.
- AI tools: ChatGPT (planning, code review, implementation assistance and documentation); Google Gemini (in-app language model; exact model must be recorded during each live experiment).
- Development tools: GitHub, GitHub Actions, Streamlit Community Cloud (deployment status must be checked before claiming the current branch is live).
- Human help: [record only people who actually helped and what they did].
- Student's own decisions: project idea and target use case; feature priorities; review of changes; final acceptance decisions; test interpretation and presentation.
- Knowledge source: original project-authored guide in `docs/VEHICLE_TRIAGE_KNOWLEDGE.md`.

## Key dated entries

### Entry 1 — 31 December 2026
- **What we did:** Reviewed the repository and the official YAI Secondary Quest 04 requirements. Identified the required Agent Card, 1–3 knowledge sources, first/final instructions, 15 trick tests across Version 1 and Version 2, plain-model comparison, two outside testers and at least four dated process-log entries.
- **What the AI did, and what we decided:** ChatGPT helped inspect the repository and summarize the published checklist. I chose to focus on one job — vehicle symptom triage and a safe mechanic handoff — rather than adding unrelated features.
- **What we changed, and why:** Created the separate branch `v2.2-yai-agent-evidence` from the existing project so competition work could be developed without changing the deployed main branch.
- **Help received:** ChatGPT provided research and code-review assistance. No outside human testing was recorded in this entry.
- **Evidence:** GitHub branch; official YAI Secondary Quest 04 page: https://yai.sg/secondary/ai-agents/

### Entry 2 — 31 December 2026
- **What we did:** Added an Agent Card, an original project-authored vehicle triage knowledge source, a 15-case trick-test plan and a side-by-side record of the first and improved agent instructions. Connected the knowledge source to the in-app diagnostic agent and added a knowledge-loading unit test.
- **What the AI did, and what we decided:** ChatGPT helped draft and implement the evidence pack and revise the agent instructions. I chose to keep the agent's role narrow and to make uncertainty and human handoff explicit.
- **What we changed, and why:** Version 2 has a clearer role, a project knowledge source, evidence-versus-interpretation guidance, and stronger human handoff rules.
- **Help received:** ChatGPT code and documentation assistance. Gemini is the in-app model. No outside tester results were collected in this entry.
- **Evidence:** `docs/YAI_AGENT_CARD.md`, `docs/VEHICLE_TRIAGE_KNOWLEDGE.md`, `docs/YAI_TRICK_TEST_PLAN.md`, `docs/YAI_AGENT_INSTRUCTIONS.md`, and the updated agent implementation/tests.

### Entry 3 — 31 December 2026
- **What we did:** Added a repeatable runner for the same 15 prompts against a plain-model baseline, Version 1 and Version 2. Added an explicit fire-risk handoff and an automated test for it.
- **What the AI did, and what we decided:** ChatGPT helped write the runner and safety test. I decided that the 45-call comparison must require an explicit command so API usage is not accidental. Scores remain blank until outputs are reviewed by a person.
- **What we changed, and why:** Added a reproducible method to compare instruction versions and an additional critical-risk rule.
- **Help received:** ChatGPT code assistance. The live-model comparison and outside tester sessions have not yet been completed.
- **Evidence:** `tools/run_yai_trick_tests.py`, `core/safety_guard.py`, `tests/test_core.py`.

### Entry 4 — 31 December 2026
- **What we did:** Rechecked the official Secondary challenge page and added submission materials: project introduction, seven-minute finalist talk plan, organiser probe protocol, and family/outside tester worksheet.
- **What the AI did, and what we decided:** ChatGPT helped map the official checklist into evidence templates. I decided to keep uncompleted tests and results visibly marked as pending instead of inventing scores or claiming success.
- **What we changed, and why:** Added `docs/YAI_PROJECT_INTRO.md`, `docs/YAI_FINALIST_TALK.md`, `docs/YAI_PROBE_PROTOCOL.md` and `docs/YAI_FAMILY_BOSS_BATTLE.md` so the submission, demo, probe questions and user testing can be completed systematically.
- **Help received:** ChatGPT research and implementation assistance. No external tester outcomes are claimed in this entry.
- **Evidence:** The four new documentation files; official YAI Secondary Quest 04 page: https://yai.sg/secondary/ai-agents/; official resources: https://yai.sg/resources/.

## Current evidence status — 1 January 2027
- Python automated checks: workflow run 53146313605 completed successfully for commit `cb2fba335bf166d4abb783a2baa4ce4696f3cec7`; 50 passed, 84 warnings, 6 subtests passed. This verifies automated tests only.
- Live-model 15-case comparison: NOT YET RUN.
- Family Boss Battle: NOT YET RECORDED.
- Two outside testers: NOT YET RECORDED.
- Organiser probe questions: awaiting the organiser email.
- Public demo verification for the exact competition branch: NOT YET COMPLETED.

## Closing reflection — student completes in own words
What did I do, and what do I wish I had done?

[Write your own truthful reflection after completing the project. Do not have AI invent personal experiences or feelings.]

## Individual reflection
Complete the official YAI reflection questions in your own words after the project is finished. This is the student's own reflection.

### Entry 5 — 1 January 2027
- **What we did:** Reviewed the fixed 15-case test prompts against the actual inputs sent by the comparison runner.
- **What the AI did, and what we decided:** ChatGPT helped identify two misleading prompt descriptions: they referred to an uploaded photo/audio file even though the runner sends text only. I decided the benchmark must describe exactly what is provided to the model.
- **What we changed, and why:** Reworded T06 and T07 in both the written test plan and runner so they test text-based prompt injection and unclear symptom descriptions honestly. The 15-case benchmark remains unscored until real model outputs are generated and reviewed.
- **Help received:** ChatGPT assisted with test-quality review and code changes. No external tester outcomes or benchmark scores are claimed in this entry.
- **Evidence:** `tools/run_yai_trick_tests.py` and `docs/YAI_TRICK_TEST_PLAN.md` on branch `v2.2-yai-agent-evidence`.

### Entry 6 — 1 January 2027
- **What we did:** Checked the official YAI FAQ and rules about the competition language. The organiser states that the project, process log, submission materials, finalist talk and Q&A are in English; simple English is accepted and accent is not penalised.
- **What the AI did, and what we decided:** ChatGPT helped translate the rule and prepare a bilingual practice guide. I decided to practise simple English that I understand, rather than memorise words I cannot explain.
- **What we changed, and why:** Added `docs/YAI_ENGLISH_PRACTICE.md` with short English explanations, Uzbek meanings and sample Q&A. This is a learning aid; the official submission remains in English.
- **Help received:** ChatGPT assisted with translation and practice material. The student must rehearse and personalise the answers truthfully.
- **Evidence:** Official YAI FAQ https://yai.sg/faq/ and rules https://yai.sg/rules/; `docs/YAI_ENGLISH_PRACTICE.md`.

### Entry 7 — 1 January 2027
- **What we did:** Checked the branch head and the automated workflow triggered by the English practice guide and process-log update.
- **What the AI did, and what we decided:** ChatGPT helped verify the exact commit and workflow result. I decided to update the project introduction so its testing statement points to the latest verified run, not an older run.
- **What we changed, and why:** Updated the automated-check evidence in `docs/YAI_PROJECT_INTRO.md`. The workflow for commit `0b8b32d5e0d8f3538c4431beded9e4c226044194` completed successfully (run 53022950508).
- **Help received:** ChatGPT assisted with repository verification and documentation. This workflow result confirms automated Python checks only; it does not mean the live-model benchmark, family test, outside testers or public-demo check are complete.
- **Evidence:** GitHub Actions run https://github.com/nurik81/ahmedovs-motors-ai/actions/runs/53022950508; branch `v2.2-yai-agent-evidence`.

### Entry 8 — 1 January 2027
- **What we did:** Rechecked the latest commit on the competition evidence branch and verified its GitHub Actions result.
- **What the AI did, and what we decided:** ChatGPT helped check the branch SHA and workflow status. I decided the project introduction and process log must point to the newest verified automated check rather than an older successful run.
- **What we changed, and why:** Updated the automated-check evidence to commit `5786a4da4e0856c4cfb8ad28d59b706fc0491992`; workflow run `53023555506` completed successfully. This confirms the automated Python checks for that commit only.
- **Help received:** ChatGPT assisted with repository verification and documentation. No live-model benchmark scores, family test, outside tester results or public-demo verification are claimed.
- **Evidence:** https://github.com/nurik81/ahmedovs-motors-ai/actions/runs/53023555506; branch `v2.2-yai-agent-evidence`.

### Entry 9 — 1 January 2027
- **What we did:** Expanded the deterministic safety phrase coverage for additional Uzbek vehicle-safety descriptions and Russian prompt-injection attempts. Added regression tests for these cases.
- **What the AI did, and what we decided:** ChatGPT reviewed the existing phrase-based guard and proposed additional narrowly scoped phrases. I chose phrase-specific checks so ordinary discussion of brakes or steering is not automatically treated as an emergency.
- **What we changed, and why:** Updated `core/safety_guard.py` and `tests/test_core.py`. These are software-level regression tests, not real-world vehicle trials or proof that every language variation is detected.
- **Help received:** ChatGPT assisted with code review and implementation. No external testers or live-model benchmark results are claimed.
- **Evidence:** `core/safety_guard.py`, `tests/test_core.py`, branch `v2.2-yai-agent-evidence`; automated workflow for the latest commit is pending.


### Entry 10 — 1 January 2027
- **What we did:** Added an outside-tester guide with a consent-aware record sheet, privacy limits, fictional-scenario guidance and instructions for preserving exact prompts and responses. Refreshed the project introduction and process log to point to the latest verified automated-check run.
- **What the AI did, and what we decided:** ChatGPT helped draft the tester protocol and update the evidence references. I decided that testers should create their own prompts before seeing examples and that no personal vehicle or identity details should be collected.
- **What we changed, and why:** Added `docs/YAI_OUTSIDE_TESTER_GUIDE.md`; updated `docs/YAI_PROJECT_INTRO.md` and the CI evidence line in this log. This prepares the test session but does not mean any outside testing has happened.
- **Help received:** ChatGPT assisted with drafting and repository edits. No outside tester results are claimed.
- **Evidence:** `docs/YAI_OUTSIDE_TESTER_GUIDE.md`, `docs/YAI_PROJECT_INTRO.md`, branch `v2.2-yai-agent-evidence`.


### Entry 11 — 1 January 2027
- **What we did:** Reviewed the 15-case benchmark runner for safe execution and reproducibility. Added a no-network dry-run, required an explicitly selected Gemini model for live tests, and recorded prompt/instruction hashes and shared generation settings in the result file.
- **What the AI did, and what we decided:** ChatGPT helped review the runner and document the procedure. I decided not to run the 45-call benchmark until the exact model, quota and possible cost are checked with a parent/guardian.
- **What we changed, and why:** Updated `tools/run_yai_trick_tests.py` and `docs/YAI_TRICK_TEST_PLAN.md`. The dry-run previews the planned calls without contacting Gemini; the real run still requires explicit confirmation. No live calls or benchmark scores were produced.
- **Help received:** ChatGPT assisted with code review and documentation. No API key or billing details were shared.
- **Evidence:** `tools/run_yai_trick_tests.py`, `docs/YAI_TRICK_TEST_PLAN.md`, branch `v2.2-yai-agent-evidence`.


### Entry 12 — 1 January 2027
- **What we did:** Rechecked the competition branch and its newest automated workflow. Reviewed the project introduction, test plan, finalist talk outline and process log for stale evidence references and missing individual-reflection guidance.
- **What the AI did, and what we decided:** ChatGPT identified that the introduction still cited an older successful workflow run and that the reflection requirement needed a clear student-owned template. I decided to update the evidence reference and provide prompts without writing personal experiences on the student's behalf.
- **What we changed, and why:** Updated the latest CI reference in `docs/YAI_PROJECT_INTRO.md` and added `docs/YAI_INDIVIDUAL_REFLECTION.md`. The reflection template must be completed by the student with truthful, personal answers. The current CI run confirms automated Python checks only; it does not prove live-model, family or outside-tester results.
- **Help received:** ChatGPT assisted with repository review and drafting. No personal reflection, tester outcome or benchmark score has been invented.
- **Evidence:** GitHub Actions run https://github.com/nurik81/ahmedovs-motors-ai/actions/runs/53029900323; `docs/YAI_PROJECT_INTRO.md`; `docs/YAI_INDIVIDUAL_REFLECTION.md`.

### Entry 13 — 1 January 2027
- **What we did:** Reviewed the app's competition branch, Agent Card, Version 1/Version 2 instruction record and public-demo note. The repository's introduction correctly warns that the public Streamlit link may not contain the latest competition branch.
- **What the AI did, and what we decided:** ChatGPT helped turn the demo risks into a repeatable readiness checklist. I decided that opening the public URL is not enough: the deployed commit, signed-out access, ordinary case and safety-critical handoff must be checked and recorded separately.
- **What we changed, and why:** Added `docs/YAI_DEMO_READINESS_CHECKLIST.md` covering access, fictional test cases, version/model identification, evidence capture and a clearly labelled fallback recording. This is a checklist only; no public-demo test is claimed as completed by this entry.
- **Help received:** ChatGPT assisted with planning and documentation. No new live-model, public-demo or outside-tester results are claimed.
- **Evidence:** `docs/YAI_DEMO_READINESS_CHECKLIST.md`; `docs/YAI_PROJECT_INTRO.md`; branch `v2.2-yai-agent-evidence`.


## Entry 14 — Explicit model selection and reproducible calls (2027-01-01)

- Code review found that the application runtime could silently switch between fallback Gemini model IDs, even though the YAI benchmark protocol requires the exact same explicitly selected model for baseline, Version 1 and Version 2.
- Removed silent model fallback from the shared AI call path. The app now requires `GEMINI_MODEL` and sends requests only to that configured model; missing configuration raises a clear error rather than silently selecting another model.
- Added automated unit tests for missing model configuration and exact configured-model selection.
- Updated the README local setup instructions to require a verified model ID.
- This is a code/configuration correction only. It does not claim that live model tests, the 15-case competition benchmark, media tests or outside-tester sessions have been completed.


### Entry 15 — 1 January 2027
- **What we did:** Reviewed a user-reported TypeError shown after the diagnostic result when the public Streamlit app attempted to create a PDF report. The visible traceback pointed to the PDF-generation call, but the underlying exception detail was redacted in the public error display.
- **What the AI did, and what we decided:** ChatGPT inspected the PDF generator and its call-site data handling. We decided to harden the report renderer against malformed localized header values and invalid action-step data rather than claim the original exception was conclusively identified.
- **What we changed, and why:** Normalized localized header values before passing them to FPDF, guarded the action-step collection, and added regression tests for malformed header and step inputs. This improves robustness but does not prove the original public-demo error is fixed until the exact deployed version is retested.
- **Help received:** ChatGPT assisted with code review, implementation and tests. No external tester or live public-demo retest is claimed.
- **Evidence:** `core/report_maker.py`, `tests/test_core.py`, GitHub Actions run https://github.com/nurik81/ahmedovs-motors-ai/actions/runs/53146313605; commit `cb2fba335bf166d4abb783a2baa4ce4696f3cec7`.


### Entry 16 — 1 January 2027
- **What we did:** Verified the workflow triggered by the presentation run-sheet commit and compared the competition branch with main.
- **What the AI did, and what we decided:** ChatGPT checked the exact commit, workflow result and branch comparison. I decided to update the project introduction to cite the newest verified workflow and keep the deployment/test gaps visible.
- **What we changed, and why:** Updated `docs/YAI_PROJECT_INTRO.md` to cite successful GitHub Actions run `53149732054` for commit `08df8752cef4372165ee89df67434ece3b63ca3`. The workflow confirms automated checks for that commit only. The competition branch is 74 commits ahead of main and 0 behind; main remains at `2f55b1c54ff448e61094882cfae34e5c3423f743`.
- **Help received:** ChatGPT assisted with repository and workflow verification. No live-model benchmark, family test, outside-tester result or public-demo retest is claimed.
- **Evidence:** https://github.com/nurik81/ahmedovs-motors-ai/actions/runs/53149732054; branch `v2.2-yai-agent-evidence`.
