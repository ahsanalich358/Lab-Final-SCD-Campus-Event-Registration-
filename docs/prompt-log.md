# Prompt log and saved AI outputs

## Original user interaction

> here is my lab final and sample prompt is given do good prompt engineering give me complete good lab final in easy and understanding way and if diagrams need use good colour combinations and graphics and solve this correctly

Follow-up instructions, in order:

> focus on good prompt engineering

> easy coding

> coding standard should fulfil software construction concepts such as no complexity

> and also follow the lab final complete requirements completely

The user supplied a seven-part template. The assistant wrote and used the following working prompts in this session. They are task instructions created during development, not additional messages attributed to the student. The response notes summarise the assistant's output. The full register, code, tests, decisions and unedited execution logs are included separately. The prompts are grouped by task. Prompt 07 is the extra simplicity review.

Saved assistant update:

> The supplied defect let a second student book the only seat, leaving −1 seats. Changing `>` to `>=` fixed it, and the same test passed. The expanded suite now passes all 27 tests with 100% statement and branch coverage across both application files. I also captured the local pipeline’s failed and successful runs.

## Prompt 01

Act as a requirements analyst for a university lab.

Build a verified requirements register and a prioritised set of user stories.

Inputs | Students view events, register and cancel. An admin adds events. Task 2 rejects blank names, unknown IDs, duplicates and full events.

Expected output | Give each rule an ID, type, source and test. Write at least six functional rules, two quality rules and six MoSCoW stories. Explain every Must.

Handle | Ask what “available” means when the last seat is taken. Rewrite “validate input” and “clear feedback” as measurable checks.

Constraints | Label assumptions. Check each candidate against the brief. Challenge the suggestion that every registration needs an email receipt.

Include | Trace one seat from open to full to open again. Name one rejected idea and explain why.

**Saved response note**

Extracted view, register, cancel and add. Task 2 supplied four rejection rules. The resulting eight functional and two quality requirements are in plan.md. A full event can still be cancelled by ID. Removed automatic email because the scenario supplies no contact address.

## Prompt 02

Act as a Python 3.13 developer teaching a beginner.

Build a command-line app with add_event, list_available, register and cancel. Keep input and printing separate from the event rules.

Inputs | Use a title, a positive integer capacity, a generated positive ID and a student name. Compare names within each event after cleaning spaces and case.

Expected output | Return event summaries with seats left. Print a short success or error message for each action. Require an admin check before adding events.

Handle | Reject blank names, bad IDs, duplicates, full events and missing bookings. Check all rules before changing a booking.

Constraints | Use memory only, standard library code and small documented functions. Keep the admin secret outside the source.

Include | Show how to run the menu. For one seat, book Ali, reject Sara, cancel Ali and then admit Sara.

**Saved response note**

Implemented a terminal menu in app.py and a separate registry in events.py. The simpler API prints public summaries in the menu. See evidence/demo.txt for the Ali and Sara example.

## Prompt 03

Act as a Python reviewer checking the actual registration code.

Build a short review of how the program stores names and shows events.

Inputs | Read events.py and app.py. Compare “ Ali  Khan ” with “ali khan”. Try cancelling with “ALI KHAN”. Inspect what list_available returns.

Expected output | For each issue give the function, a concrete example, a proposed change and a test that would prove it works.

Handle | Two people may share a name. A student may join two different events. Treat these as separate cases.

Constraints | Keep the public methods simple. Compare a shared name helper with separate conversions. Consider whether the menu needs the live roster.

Include | Accept one change and reject or adapt another. Justify both against the source. Identify any remaining limitation.

**Saved response note**

Moved repeated name cleaning into student_key. Kept each roster private to the registry API. Test results for mixed-case cancellation and separate events are in evidence/final-tests.txt. See review.md.

## Prompt 07

Act as a software construction reviewer helping a beginner.

Build a simpler version of the menu and check its complexity.

Inputs | Inspect run(), its repeated input lines and the Radon result B (6). Preserve choices 0 through 4 and all messages.

Expected output | Separate one action from the loop. Keep each function at Radon A (1 to 5). Report before and after scores and the lint result.

Handle | Bad input must show a reason and return to the menu. A wrong admin key must leave the list unchanged.

Constraints | Use clear names, small functions and plain if statements. Avoid extra frameworks, repeated logic and changes to the public API.

Include | Run the whole test suite. Explain the effect of the refactor and what a low score cannot prove.

**Saved response note**

Extracted handle_choice. run changed from B (6) to A (4), and handle_choice scored A (4). All 27 cases passed. Lower complexity alone cannot verify correct seat allocation. See evidence/quality.txt.

## Prompt 04

Act as a pytest engineer testing the public methods in events.py.

Build a repeatable test suite and demonstrate the supplied capacity defect on a separate Git revision.

Inputs | Start with a fresh registry per test. Use Tech Talk with one seat. Register Ali, then try Sara. Also test listing, duplicates, bad IDs, blank names and cancellation.

Expected output | Record a green baseline, then change only the full-event guard from >= to >. Run the same capacity test and capture the failure.

Handle | Check the booking count after rejection. Make sure that a duplicate test has a seat left so that a full event cannot hide a duplicate error.

Constraints | Never weaken assertions. Keep the faulty revision out of the final working tree. Use actual terminal output.

Include | Give the test name, expected exception, observed result and Git revisions so the failure can be repeated.

**Saved response note**

At b9fb957 seven tests passed. At c20c8ff test_capacity_limit expected ValueError and saw no exception. See evidence/failing-test.txt and evidence/ci-fail.txt.

## Prompt 05

Act as a debugger. Use the failing test and the source before editing.

Build a diagnosis, a minimal fix and an extra boundary test.

Inputs | Read the failure log, test_capacity_limit and the register method from the failing revision. Compare the number of bookings with capacity.

Expected output | State a hypothesis first. Trace the comparison at zero and one booking for a one-seat event. Show the smallest fix and rerun the unchanged test.

Handle | After Alice cancels, let Bilal take the last seat. Try a third name. Check that exactly one seat was released and that the event is full again.

Constraints | Change the rule only if the trace confirms the cause. Keep the before and after results separate. Measure application coverage only.

Include | Report the updated test count and a behaviour that passing coverage alone cannot establish.

**Saved response note**

Initial diagnosis: equality slips through the > guard. A trace reached -1 seat. Restoring >= at 6833bf4 made the same test pass. The extra refill test protects against an extra cancellation. See evidence/diagnosis.txt, passing-test.txt and coverage.txt.

## Prompt 06

Act as a release engineer reviewing this small Python project.

Build a GitHub Actions workflow and an evidence checklist for the team.

Inputs | Inspect the app, its docstrings, requirements-dev.txt and tests. Use Python 3.13, a push trigger and read-only repository access.

Expected output | Give the workflow YAML, two risks with fixes, a checked docstring and an AI-use declaration. Run the same test steps on faulty and fixed revisions.

Handle | A failed test must stop the job. Check missing admin credentials and malformed input. Show how to reproduce both outcomes.

Constraints | Never print credentials or invent run links. Label local pipeline logs clearly. Distinguish completed checks from student verification.

Include | Report each exit status, one configuration line to inspect by hand and the precise evidence file for each claim.

**Saved response note**

Reviewed input and admin checks, docstrings and push permissions. The local YAML commands returned job exits 1, 0 and 0. See verification.md and evidence/ci-*.txt. Manual student confirmation is kept separate.

