# CSE325 | Campus Event Registration

Open the extracted CampusEvents folder in VS Code. Use Python 3.13, Git and the integrated terminal. The working code is on main. The application alone uses only Python's standard library.

## Windows PowerShell

Run these commands from the folder containing app.py. Using the environment's interpreter directly avoids activation issues.

```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-dev.txt
.\.venv\Scripts\python.exe app.py
```

The menu starts with Tech Talk (#1, one seat). Choose 1 to list, 2 to book Ali at ID 1, then 2 to try Sara at ID 1. Choose 3 and enter ID 1 and Ali. Now Sara can book. Choose 0 to exit. Each launch resets the data.

To demonstrate option 4, start a new session with a temporary admin key. Type your own practice key at the hidden setup prompt and repeat it at the admin prompt. No key is needed for the student options.

```powershell
$env:CAMPUS_ADMIN_KEY = .\.venv\Scripts\python.exe -c "import getpass; print(getpass.getpass('Set a temporary admin key: '))"
.\.venv\Scripts\python.exe app.py
Remove-Item Env:CAMPUS_ADMIN_KEY
```

Choose 4, enter the key, then Debate and 2. Choose 1 to see both events. Use dummy data only.

## Tests and quality checks

```powershell
.\.venv\Scripts\python.exe -m pytest -v | Tee-Object my-tests.txt
.\.venv\Scripts\python.exe -m coverage run --branch --source=events,app -m pytest -q
.\.venv\Scripts\python.exe -m coverage report -m
.\.venv\Scripts\python.exe -m pip install -r requirements-quality.txt
.\.venv\Scripts\radon.exe cc events.py app.py -sa
.\.venv\Scripts\ruff.exe check events.py app.py tests
git log --oneline --reverse
git diff capacity-bug capacity-fix
```

## Repeat the same failing and passing test without changing main

Run once from the project root. The two worktrees are separate sibling folders. Both commands use the original virtual environment. The first test should fail, the second should pass.

```powershell
$python = (Resolve-Path .\.venv\Scripts\python.exe).Path
git worktree add --detach ../lab-bug capacity-bug
git worktree add --detach ../lab-fix capacity-fix
Push-Location ../lab-bug
& $python -m pytest -q tests/test_events.py::test_capacity_limit
Pop-Location
Push-Location ../lab-fix
& $python -m pytest -q tests/test_events.py::test_capacity_limit
Pop-Location
```

## macOS or Linux

```bash
python3.13 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-dev.txt -r requirements-quality.txt
export CAMPUS_ADMIN_KEY="$(python -c 'import getpass; print(getpass.getpass("Temporary key: "))')"
python app.py
unset CAMPUS_ADMIN_KEY
python -m coverage run --branch --source=events,app -m pytest -q
python -m coverage report -m
radon cc events.py app.py -sa
ruff check events.py app.py tests
```

## Evidence

- docs/prompt-log.md contains the prompts and saved AI responses. docs/plan.md covers the register and backlog.
- docs/review.md and docs/verification.md explain the design, security, test evidence, pipeline method and use of AI.
- evidence/ contains real terminal logs. ci-fail.txt, ci-fix.txt and ci-final.txt come from local pushes. No GitHub account is needed to inspect them.
- .github/workflows/tests.yml is ready for push events in a GitHub repository with Actions enabled. This copy has no external remote.
- The ZIP contains a Git repository including the hidden .git directory. If an extractor drops it, use the history.bundle included alongside the repository and run git clone history.bundle RestoredCampus from the extracted parent directory.
- The paper calls for your own computer run and manual verification. Use STUDENT-CHECK.md to record those steps. Do not include the virtual environment, credentials or personal data in a submission.
