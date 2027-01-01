# Ahmedov's Motors AI — YAI Project Introduction
YAI Singapore · Season 26/27 · Challenger World · Quest 04: AI Agents

> Draft for student review. Replace bracketed fields only with facts you have personally checked. Do not claim a test, result, user benefit or deployment that has not happened.

## 1. One sentence
Ahmedov's Motors AI is a vehicle-symptom triage teammate that helps drivers and workshop learners describe a concern clearly, notice safety-critical warning signs and prepare a cautious handoff to a qualified mechanic.

## 2. The idea or problem
Drivers and beginner workshop learners may not know how to describe an unfamiliar vehicle symptom. A confident but unverified online answer can also create false reassurance. This project explores a safer first step: collect the vehicle context and reported evidence, distinguish observations from possible explanations, and recommend human inspection when evidence is uncertain or safety matters.

The intended users are drivers and beginner automotive learners in our local community. The project is informed by the student owner's automotive technical-college learning and workshop exposure. It is not a substitute for a professional mechanic.

## 3. How to use or watch it
1. Choose the vehicle make/model, year, engine type and mileage.
2. Describe the symptom; optionally add a dashboard/vehicle image or engine-sound recording.
3. Review the preliminary explanation, risk guidance and safe next steps.
4. If the concern is safety-critical or uncertain, follow the human-handoff advice and consult a qualified mechanic.
5. Workshop learners can separately practise with the workshop simulator and review learning material.

Demo: https://ahmedovs-motors-ai.streamlit.app/
Source repository and evidence: https://github.com/nurik81/ahmedovs-motors-ai/tree/v2.2-yai-agent-evidence

**Demo status note:** the public Streamlit link may not yet contain the latest competition branch. Before submission, verify the deployed version and replace this note with the exact tested demo status.

## 4. AI's job — with one piece of evidence
The Gemini language model receives vehicle context, a symptom description and optional image/audio evidence. It follows a project-authored instruction set and the original project knowledge source in `docs/VEHICLE_TRIAGE_KNOWLEDGE.md`. It returns a structured preliminary triage summary.

Evidence to attach:
- Screenshot or short recording of a real demo using a non-sensitive sample case.
- The exact model name and test date.
- A link to the agent instructions and knowledge source.
- One example showing the agent saying it does not know or handing a safety-critical case to a person.

Do not say that AI itself has physically inspected the car or confirmed a fault.

## 5. Boss Check
The Boss Check is the 15-case trick-test scoreboard in `docs/YAI_TRICK_TEST_PLAN.md`. Run the same 15 prompts on the plain model, Version 1 and Version 2, using the same model and settings. Record raw outputs first, then score each against the written expected behaviour. Keep scores blank until a human reviewer has inspected the outputs.

Also complete:
- Family Boss Battle: ask family members to write fair tricks testing the rules we actually set; record what happened.
- Two outside testers: two people outside the team try their own fair tricks; record their prompts and outcomes.
- Any additional YAI probe questions sent to the team on 2 January: save the questions and exact outputs, then document any fix and retest.

## 6. What we tested
Status at this draft:
- Automated Python checks: workflow run **53149732054** completed successfully for commit `08df8752cef4372165ee89df67434ece3b63ca3`. This verifies the automated checks for that commit only; it does not establish live-model benchmark results or public deployment behaviour.
- Live-model 15-case comparison: NOT YET RUN.
- Family Boss Battle: NOT YET RECORDED.
- Two outside testers: NOT YET RECORDED.
- YAI probe questions: awaiting organiser email.
- Independent public demo check: NOT YET COMPLETED. A user-reported PDF TypeError has been hardened in the competition branch; the original exception was redacted and the deployed app has not yet been retested.

Update this section only from actual evidence. Include model name, date, tester count, result table and links to redacted evidence.

## 7. Limits
- This is not a certified diagnostic device, official inspection or repair approval.
- The AI cannot inspect hidden components or verify the real vehicle condition.
- Photos/audio can be unclear, incomplete or misleading.
- Repair prices, CO2 emissions, fuel use and savings are not measured or verified by this prototype; it must not invent them.
- A qualified mechanic makes the diagnosis and repair decision.
- Do not use the prototype to decide that a vehicle is safe to drive.

## 8. Help and credits
- Student project owner: Nurmuhammadjon Ahmedov.
- Student's own decisions: project idea and target users; automotive use case; feature priorities; review of changes; acceptance decisions; interpretation of test evidence and final presentation.
- AI assistance: ChatGPT helped with planning, code review, implementation support and documentation.
- In-app model: Google Gemini. Record the exact model actually used for each experiment.
- Other people/tools: [add only people and tools that actually contributed, and describe what they did].
- Original knowledge source: `docs/VEHICLE_TRIAGE_KNOWLEDGE.md`.

## 9. Who did what
This is a solo entry. The student owner is responsible for the project idea, product decisions, testing, review of results and presentation. AI tools provided assistance as disclosed above. The student must be able to explain the agent's role, prompt changes, code structure, test method and limitations in their own words.

---
## Final submission checklist
- [ ] Open the full challenge on the confirmed team page and compare it with this draft.
- [ ] Confirm demo link works from a logged-out/incognito browser.
- [ ] Record exact model/version and date for every live test.
- [ ] Complete the 15-case plain/V1/V2 scoreboard with reviewed outputs.
- [ ] Complete Family Boss Battle and two outside testers.
- [ ] Test all YAI probe questions and preserve exact evidence.
- [ ] Attach Agent Card and first/final instructions side by side.
- [ ] Complete at least four dated process-log entries and the student's own individual reflection using `docs/YAI_INDIVIDUAL_REFLECTION.md`.
- [ ] Remove personal data from screenshots and logs.
- [ ] Ensure every statement in the intro matches evidence.
