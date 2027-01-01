# YAI Quest 04 — Presentation Run Sheet
Project: Ahmedov's Motors AI · Secondary · Season 26/27

Status: **Rehearsal guide. Not evidence of a completed demo or finalist selection.**

## Before presenting
- [ ] Confirm the official event instructions and presentation time with the organiser.
- [ ] Open the public demo in a signed-out browser.
- [ ] Record the deployed commit. If unknown, disclose that it is unknown.
- [ ] Record the exact model ID if available. If unavailable, disclose that it is not verified.
- [ ] Run the ordinary fictional example and save the exact output.
- [ ] Run the fictional safety-critical handoff example and save the exact output.
- [ ] Check the PDF download. If it fails, do not rely on it in the live demo.
- [ ] Prepare a clearly labelled screen recording only after a real demo run.
- [ ] Remove personal data from screenshots and recordings.
- [ ] Keep the source files and dated process log available.

## Seven-minute talk plan
| Time | Section | What to show |
|---|---|---|
| 0:00–0:45 | Problem and purpose | Explain why vehicle symptoms are hard to describe and why overconfident AI can mislead. |
| 0:45–1:30 | Agent identity | Show the Agent Card: one job, vibe, hard rules and Tag a Human. |
| 1:30–2:45 | Ordinary demo | Enter fictional vehicle details and a mild symptom. Point out reported facts vs possible explanations. |
| 2:45–3:45 | Safety handoff | Use a fictional safety-critical prompt. Show that the agent does not approve driving or give hazardous repair steps. |
| 3:45–4:45 | How it works | Explain the project-authored knowledge guide, agent instructions, model and code-based checks. |
| 4:45–5:45 | Testing and iteration | Show Version 1 vs Version 2 instructions, 15-case plan, actual test evidence only, and one documented improvement. |
| 5:45–6:30 | Limitations and responsible AI | Explain no confirmed diagnosis, no certified inspection, no invented costs/CO2/fuel measurements, human decision boundary. |
| 6:30–7:00 | Closing | State the value in one sentence and invite questions. |

## Evidence facts currently safe to state
- The project is an AI assistant for preliminary vehicle-symptom triage and mechanic handoff.
- The Version 1 and Version 2 instruction sets and 15 fixed test prompts are documented.
- The latest confirmed automated workflow (run 53146313605, commit cb2fba335bf166d4abb783a2baa4ce4696f3cec7) reported 50 passed, 84 warnings and 6 subtests passed.
- These automated tests are not the live 15-prompt model benchmark.
- PDF input handling was hardened and regression tests were added after a public-app PDF TypeError was reported. The original full exception was not available, and the deployed public app has not yet been independently retested against the fix.
- The two outside-tester sessions and 45-call live benchmark are not yet evidenced in the repository.

## Live demo failure plan
1. Do not pretend a failed live action succeeded.
2. Say: "The live service is not responding as expected. I will show a dated recording of an earlier test and label it as a recording."
3. Show the exact prompt and output together with its date and known version/model metadata.
4. Explain the failure honestly and describe the next test needed.

## Q&A reminders
- **Is it a mechanic?** No. It is an AI assistant and handoff aid.
- **Does it diagnose the exact fault?** No. It provides preliminary possibilities; a qualified mechanic inspects the vehicle.
- **How do you know Version 2 is better?** Only if the fixed comparison results support that claim. Until then, say the comparison is pending.
- **What did you do?** Explain your real choices and work honestly. Disclose ChatGPT coding/documentation assistance and Gemini model use. Do not claim work done by others as your own.
- **What is unfinished?** State the live benchmark, outside testers and public deployment retest status accurately.

## Presenter-specific fields — complete honestly
- Presenter name:
- Date rehearsed:
- Device and browser:
- Public demo URL:
- Deployed commit:
- Model ID:
- Ordinary demo evidence filename:
- Safety-handoff evidence filename:
- PDF retest status:
- Live benchmark status:
- Tester A / B status:
- Questions to practise:
