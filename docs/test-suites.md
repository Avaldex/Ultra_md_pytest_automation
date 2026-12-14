# Test suites

Run these commands from the repository root with the existing virtual
environment active. Use live tests only in an authorized environment.

| Scope | Command |
| --- | --- |
| Check selected cases offline | `python -m pytest --collect-only -q -m smoke` |
| Smoke | `python -m pytest -m smoke -v -x` |
| Full regression | `python -m pytest -m regression -v -rx -x` |
| Regression excluding smoke | `python -m pytest -m "regression and not smoke" -v -rx -x` |
| Watch the cart scenario | `python -m pytest tests/test_cart.py -v --headed --slowmo 500 -s` |

Smoke covers cart quantity and removal, a single TV filter, opening the
sign-in form, restoring all promotions, and changing a search query.
All collected tests belong to regression. Known defects use strict XFAIL
for specific mismatches. The `-x` flag stops on the first unexpected failure.

The cart test uses an isolated guest session. It reads the product price,
checks the line amount, subtotal and total at quantities 1, 2 and 1, then
removes the item and verifies the empty state. It never starts checkout.

The pytest header prints the run directory under `test-results/`. Look in
the cart test folder for four numbered PNGs. Failed browser tests also
retain Playwright traces. Footer runs create `footer/index.html`.

## Allure reports

Install the Python dependencies and local report generator from the project
root. The generator requires Java on PATH. The commands below use Windows
PowerShell, npm and the existing virtual environment.

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
npm.cmd install --prefix .venv/allure-cli --no-audit --no-fund --ignore-scripts allure-commandline@2.46.2
.\.venv\Scripts\python.exe -m pytest tests/test_cookie_fixture.py -v
```

The cookie tests run without contacting the store. Each normal run writes
Allure data to `reports/<timestamp>/results/`. Open the standalone
`reports/<timestamp>/html/index.html` printed in the terminal. If the CLI is
missing, the raw results remain available. To collect only raw results for
CI, pass `--alluredir=allure-results` using a fresh directory per run.

Use **Behaviors** to browse features by test module. Smoke cases have
critical severity. Pytest markers appear as tags. Known XFAIL cases are
reported as skipped with the reason in the test details.

Browser failures include available screenshots and Playwright trace ZIPs.
Keep reports private until reviewed. Traces may contain cookies, request
data and page contents. The footer gallery is stored separately.

## GitHub Actions

The [QA automation workflow](../.github/workflows/qa.yml) runs on Ubuntu
with Python 3.15 and Chromium. Pushes to `main` and `feature/**`, plus pull
requests, validate collection of both suites and run the two isolated cookie
tests. This offline profile downloads dependencies but does not visit Ultra.
It does not establish that the live regression suite passed.

Once the workflow is on the default branch, open **Actions → QA automation →
Run workflow**. Select a trusted branch and choose a profile.

| Profile | Tests |
| --- | --- |
| `offline` (default) | Cookie consent and context isolation |
| `smoke` | Five critical journeys against the live store |
| `regression` | All tests, including smoke and known defects |

Run live profiles only when the target owner permits testing from GitHub
hosted runners and the report contents are suitable for repository readers.
Live runs share one concurrency group. Pytest stops on the first unexpected
failure, including denied page access. There are no automatic retries.

Download the **qa-** artifact from the run summary and extract it. Open
`reports/allure/index.html` locally. The archive also includes
`reports/junit.xml`, raw Allure results and available Playwright evidence.
Artifacts expire after seven days. A failed test keeps the job red even
when report generation succeeds.
