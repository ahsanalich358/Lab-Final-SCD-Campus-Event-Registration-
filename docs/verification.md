# Test and release review

## 04 and 05 | Diagnosis and repair

Seven tests passed at baseline. The optional fault in the exam was introduced deliberately in c20c8ff. Only the capacity operator changed. The failing test expected ValueError when Sara requested the seat already held by Ali. The first diagnosis was that > allows equality. The trace in evidence/diagnosis.txt shows 0 > 1 is false and 1 > 1 is also false. The faulty program returned -1 free seats. Repair 6833bf4 restored >= before the set update. The unchanged test and all seven original cases passed. The diff in evidence/repair.diff shows the exact repair.

The extra refill test cancels Alice twice, checks that the second request fails, admits Bilal and refuses Hina. A faulty implementation that clears a whole roster is a separate concern. Full coverage shows which paths ran. It cannot establish that all possible names identify the right person, or that access checks suit a real campus.

## 06 | Documentation check

- Registry.add_event(title, capacity) validates before storing anything. It returns an integer ID. Invalid capacity raises ValueError and consumes no ID. See test_bad_capacity_does_not_consume_id.
- Registry.list_available() returns a new list of public rows with no names. Clearing it leaves the registry untouched. See test_list_is_independent_and_rules_are_silent.
- Registry.register(event_id, name) returns the free count after adding one key. Each rejection raises ValueError before students.add. The four-rejection test checks the original booking after each failure.
- Registry.cancel(event_id, name) removes one existing key and returns the new free count. A repeat raises ValueError without creating a seat. See test_refill_exactly_one_seat.
- add_as_admin(registry) prints a new ID on success and returns None. It raises PermissionError before insertion for a missing or incorrect key. See the two admin tests.

## Risks and corrections

1. Unchecked titles or names can contain control characters or unreasonable lengths. clean_text rejects blanks, non-printable characters and lengths over 80. The menu checks numeric input. Registry checks IDs independently.
2. An unguarded Add option would let any user create events. The terminal reads CAMPUS_ADMIN_KEY from the environment, hides the prompt with getpass and checks the key before accepting details. Missing or wrong keys fail closed. No key is stored in the project. This protects the menu in a supervised demo. It cannot protect against someone who controls the host process.
3. Returning live rosters would expose names and allow changes. The list contains only IDs, titles and counts. Students are identified by a normalised name, so a real deployment would need authenticated accounts to prevent impersonation.
4. The workflow gives contents read permission only, disables persisted checkout credentials and uses no real admin secret. Tests generate temporary keys.

## Pipeline method

A local Git post-receive hook processed pushes to an isolated bare repository. It extracted the pushed tree with git archive, checked the push trigger, read permission and Python version in the YAML, provisioned a fresh Python 3.13 environment, then ran each YAML run command in order. Pip installed packages from a local wheel cache. A nonzero result stopped the job. The Git push itself was accepted, just as a failed check can be recorded against a commit.

The faulty and corrected seven-test revisions exercised the event module only. The coverage warning about the unused menu in those two logs is expected. The expanded suite executes both modules and has no such warning. These logs demonstrate equivalent local jobs. No hosted checkout, setup action or GitHub run is claimed.

## AI-use declaration

ChatGPT generated the working prompts, requirements analysis, Python implementation, tests, Git revisions, workflow and report. The assistant inspected the capacity comparison, compared the test files and executed this work in a separate Python 3.13 environment. The local run does not establish student authorship, personal inspection or execution on the student's computer. Complete the personal check in STUDENT-CHECK.md after reviewing the work.
