# AI-Augmented QA Automation Framework for E-commerce Testing

![Python](https://img.shields.io/badge/Python-3.15-3776AB?logo=python&logoColor=white)
![pytest](https://img.shields.io/badge/pytest-9.2.0-0A9EDC?logo=pytest&logoColor=white)
![Playwright](https://img.shields.io/badge/Playwright-Chromium-2E8540)
![Allure](https://img.shields.io/badge/Allure-Reports-6847BF)
![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-workflow-2088FF?logo=githubactions&logoColor=white)

This independent QA engineering portfolio tests [Ultra.md](https://ultra.md/), an online retailer based in Moldova. Most tests use the Romanian-language interface. I have no employment relationship or official affiliation with Ultra.md.

**Can a shopper trust the product, price and destination shown on screen?** This project follows that question from manual exploration to automated regression checks. It covers finding a product, changing variants, recalculating a guest cart and navigating the storefront. The cart journey ends with an empty cart, before checkout.

**59 collected cases** · **5 smoke cases** · **3 documented defects** · **9 strict expected failures**

[Portfolio Overview](https://github.com/users/Avaldex/projects/1/views/6) · [Release v1.0.0](https://github.com/Avaldex/Ultra_md_pytest_automation/releases/tag/v1.0.0) · [Coverage matrix](#test-coverage-matrix) · [Defect reports](#defect-reports) · [Project management](#qa-engineering-project-management) · [Architecture](#architecture) · [Run locally](#run-locally) · [Reporting and CI](#reporting-and-ci)

**Quick review.** Follow [TV-001](docs/defects/TV-001/README.md) from the menu screenshot to the [parameterized regression test](tests/test_tv_diagonal_tags.py). In the observed 55–64 inch category, 52 of 60 TVs on the first page fell outside the selected range.

## Engineering highlights

| Risk | How the framework checks it |
| --- | --- |
| A valid link takes the shopper to the wrong category | [Wi-Fi shortcuts](tests/test_wifi_shortcuts.py) compare the visible label, resolved link, HTTP response, final URL and page heading. Both incorrect destinations returned HTTP 200. |
| The selected product changes unexpectedly | [Storage switching](tests/test_product_storage.py) checks the selected capacity, retained color, model and expected product code after each change. |
| The cart displays a stale total | [Guest cart](tests/test_cart.py) derives the expected amount from the product price, then checks the line amount, subtotal and total at each quantity. |
| A new regression is mistaken for a known defect | Strict XFAIL markers accept only the dedicated exception for each documented mismatch. Other failures remain visible. |

## Defect reports

Each report includes reproduction steps, expected and actual behavior, screenshots and an executable check. I track these observations in [three portfolio issues](https://github.com/Avaldex/Ultra_md_pytest_automation/issues?q=is%3Aissue%20label%3Abug). Their status reflects my own testing and does not imply acknowledgment by the storefront owner.

| ID | Finding | Evidence | Cases |
| --- | --- | --- | ---: |
| [TV-001](docs/defects/TV-001/README.md) | Five TV size shortcuts opened the unfiltered category. For 55–64 inches, 52 of 60 products fell outside the range. | [Menu](docs/defects/TV-001/menu.png) · [Results](docs/defects/TV-001/results.png) | 5 |
| [NET-001](docs/defects/NET-001/README.md) | Under *Computere și Laptopuri*, the Wi-Fi adapter and amplifier links pointed to each other's categories. | [From adapters](docs/defects/NET-001/from-adapters.png) · [From amplifiers](docs/defects/NET-001/from-amplifiers.png) | 2 |
| [LOC-001](docs/defects/LOC-001/README.md) | With the interface set to Romanian, the office equipment menu displayed “Wi-Fi адаптеры”. The destination heading was “Adaptoare Wi-Fi”. | [Menu screenshot](docs/defects/LOC-001/romanian-menu.png) | 2 |

<details>
<summary>See the TV-001 investigation</summary>

The menu offered five different ranges, yet the links shared one destination. Clicking the 55–64 inch shortcut produced a page with no diagonal selected. The first three product titles showed 116, 77 and 85 inches.

| Selected shortcut | Resulting catalog |
| --- | --- |
| ![TV diagonal menu](docs/defects/TV-001/menu.png) | ![Out-of-range TVs](docs/defects/TV-001/results.png) |

The [regression check](tests/test_tv_diagonal_tags.py) reads the diagonal from each loaded product title. It can still detect a mismatch if the site changes its URL format or inventory. A title it cannot parse fails separately.

</details>

## QA Engineering Project Management

I reconstructed the six-sprint roadmap from Git history, test results, exploratory notes and the original 20 Sprint 2 backlog IDs. The sprint assignments describe the development sequence. Card creation dates reflect the later import.

The [GitHub Project](https://github.com/users/Avaldex/projects/1) is public. You can browse all six views without signing in to GitHub.

| View | What to review |
| --- | --- |
| [Master Backlog](https://github.com/users/Avaldex/projects/1/views/1) | Trace original scenario IDs to acceptance criteria and evidence. |
| [Development Board](https://github.com/users/Avaldex/projects/1/views/2) | Compare completed work with outstanding tasks. |
| [Sprint Roadmap](https://github.com/users/Avaldex/projects/1/views/3) | Follow development from environment setup through CI and documentation. |
| [Defect Tracking](https://github.com/users/Avaldex/projects/1/views/4) | Review open findings and their automated reproductions. |
| [Technical Debt](https://github.com/users/Avaldex/projects/1/views/5) | Review stability, test data and browser coverage risks. |
| [Portfolio Overview](https://github.com/users/Avaldex/projects/1/views/6) | Start here for a summary of the portfolio. |

**How to read the board.** Done applies to the scope of each task. For example, the five TV shortcut checks are complete while [TV-001](https://github.com/Avaldex/Ultra_md_pytest_automation/issues/1) remains open. I investigated discount styling manually. Automated checks for discount amounts and rounding remain in the backlog.

## QA engineering lifecycle

| Phase | Work and evidence |
| --- | --- |
| Manual exploration | Walk through the storefront, compare shortcuts across menu sections, inspect responsive layouts and identify business rules. Prioritize risks to product identity, discoverability and cart totals. |
| Test design | Define the initial state, user action, expected outcome and evidence for failure. Select real product codes, variant combinations, empty searches and category ranges. |
| DOM investigation | Inspect HTML, accessible names, CSS classes and attributes in browser DevTools. Check locator match counts in the relevant container and confirm the visible target in Chromium. |
| Automation | Move navigation and reusable controls into Page Objects and components. Express outcomes with Playwright assertions and parameterize independent data sets. |
| Execution and triage | Run focused tests, then smoke and regression. Compare screenshots, trace events, HTTP responses and rendered state. Reproduce suspected defects manually before documenting them. |
| Review and maintenance | Review generated code and Git diffs, refactor repeated setup into fixtures, rerun affected cases and record changes in Git. The project evolved from direct UI tests to isolated contexts, reusable components and failure reporting. |

### Test design in practice

- **Equivalence partitioning and positive testing** — lowercase, uppercase and mixed-case queries must surface the same named product.
- **Negative testing and recovery** — replace a valid query with whitespace or an unknown term, check the empty state, then verify that a valid search can recover.
- **State transitions** — exercise the cart through empty → one → two → one → empty. The search tests also verify that Escape dismisses the panel while preserving the query.
- **Range checks** — compare TV sizes with inclusive limits, including an open-ended 64+ group. Inventory determines the observed sizes. Dedicated just-below and just-above boundary fixtures are outside the current scope.
- **Isolation** — compare a fresh browser context with one containing required-only consent. The support test enables functional cookies locally for TalkMe.

### Business logic and limits

The [color test](tests/test_product_color.py) checks that exactly one selection is active, the URL follows the chosen option, the image source changes and the new image loads. It checks both `complete` and `naturalWidth > 0` because a failed image can finish loading too.

The [storage test](tests/test_product_storage.py) validates positive integer prices in lei, checks the display format and compares the UI amount with `data-price`. It allows two variants to have the same price. The cart independently applies quantity arithmetic to that baseline. Both values originate on the storefront, so a shared pricing error could pass. An authoritative price feed would be needed to verify the business price itself.

Promotion coverage checks discount, installment and gift **category membership**. Discount arithmetic, crossed-out price styling, CSS pseudo-elements and full specification tables have no automated assertions here.

## Test coverage matrix

Pytest collects **59 Chromium cases from 27 functions in 16 test modules**. There are 25 storefront test functions and two technical isolation checks. Each function describes a scenario or scenario family. Parameters create separate cases, while loops and individual assertions stay inside a case. For example, 18 footer links produce 18 cases, but four color changes run as one journey.

Every case belongs to Regression. **Smoke** marks the five critical cases within that suite. **Implemented** describes available checks. **XFAIL** tracks a specific known defect. These counts describe collection, not a pass rate.

| Area | Test function | Objective | Cases | Status |
| --- | --- | --- | ---: | --- |
| [Search](tests/test_search.py) | `test_search_input_can_be_cleared` | Clear the query on the Russian homepage | 1 | Implemented |
| Search | `test_search_is_case_insensitive` | Find the same product with three capitalization patterns | 3 | Implemented |
| Search | `test_search_results_update_after_query_change` | Replace iPhone results with Samsung Galaxy results | 1 | Smoke |
| Search | `test_search_results_close_on_escape` | Dismiss results and retain the query and URL | 1 | Implemented |
| [Product discovery](tests/test_search_bordo.py) | `test_search_iphone_18_pro_and_select_bordo` | Follow a result and verify the product page | 1 | Implemented |
| [Negative search](tests/test_search_negative.py) | `test_search_replaces_previous_results_with_empty_state` | Clear stale results for unknown and whitespace-only queries | 2 | Implemented |
| Negative search | `test_search_recovers_after_no_results` | Restore results after an empty response | 1 | Implemented |
| [TV filters](tests/test_catalog_filters.py) | `test_catalog_single_diagonal_filter` | Restrict listed TVs to 55 inches | 1 | Smoke |
| TV filters | `test_catalog_reset_all_filters` | Reset two sizes and restore other sizes | 1 | Implemented |
| [Catalog navigation](tests/test_tv_diagonal.py) | `test_tv_diagonal_from_50_to_65_inches` | Open TVs through the menu and verify counters, selections and five allowed sizes | 1 | Implemented |
| [TV shortcuts](tests/test_tv_diagonal_tags.py) | `test_tv_diagonal_tag_filters_products` | Check each shortcut against product sizes | 5 | XFAIL TV-001 |
| [Wi-Fi shortcuts](tests/test_wifi_shortcuts.py) | `test_wifi_shortcut_opens_matching_category` | Match both shortcuts to their destination categories | 2 | XFAIL NET-001 |
| [Localization](tests/test_catalog_localization.py) | `test_wifi_adapter_label_is_localized_in_romanian` | Check the adapter label in the office menu | 1 | XFAIL LOC-001 |
| Localization | `test_romanian_catalog_menu_has_no_cyrillic_characters` | Scan loaded tabs and flag additional Cyrillic text separately | 1 | XFAIL LOC-001 |
| [Product color](tests/test_product_color.py) | `test_product_color_switching` | Verify color changes and loaded gallery images | 1 | Implemented |
| [Storage and price](tests/test_product_storage.py) | `test_product_storage_price_update` | Match four capacities to product codes, color and prices | 1 | Implemented |
| [Cart](tests/test_cart.py) | `test_cart_add_increase_decrease_and_remove` | Add, increment, decrement and remove a guest item | 1 | Smoke |
| [Promotions](tests/test_promo.py) | `test_promo_category_filters_cards` | Check selected filter, URL and first-page card labels | 3 | Implemented |
| Promotions | `test_all_promotions_restores_initial_campaigns` | Restore the original campaign links in order | 1 | Smoke |
| [Header](tests/test_header.py) | `test_header_navigation` | Check promotions, delivery, contacts, cart, favorites and comparison | 6 | Implemented |
| Header | `test_header_login_opens_sign_in_form` | Verify email and password fields | 1 | Smoke |
| Header | `test_header_address_opens_ultra_in_google_maps` | Verify the new tab, Maps URL and store name | 1 | Implemented |
| Header | `test_header_contact_and_schedule_dropdowns` | Switch between phone contacts and weekly hours | 1 | Implemented |
| [Footer](tests/test_footer.py) | `test_footer_navigation` | Check navigation, HTTP response, URL and H1 across three columns | 18 | Implemented |
| [Support](tests/test_support_chat.py) | `test_hover_reveals_support_channels_and_opens_online_chat` | Check hover options and the available chat or question form without submitting | 1 | Implemented |
| [Cookie fixtures](tests/test_cookie_fixture.py) | `test_consent_context_has_required_cookies` | Verify required-only consent | 1 | Implemented |
| Cookie fixtures | `test_clean_context_has_no_consent` | Detect cookie leakage into a clean context | 1 | Implemented |

## Architecture

Tests own the expected business outcomes. Fixtures provide isolated browser state. Page Objects group page-specific controls, while components model shared elements such as the header, catalog menu and support widget. Adding a footer destination means adding a data row to the existing test.

```mermaid
flowchart LR
    F[Pytest fixtures] -->|isolated context and page| T[Scenario tests]
    T --> P[Page Objects]
    T --> C[Reusable components]
    P -->|HomePage uses SearchComponent| C
    P --> B[Playwright Chromium]
    C --> B
    B --> U[Ultra.md storefront]
    T --> R[Pytest and Allure results]
    B --> E[Screenshots and traces]
    E --> R
```

<details>
<summary>Repository layout · source and documentation</summary>

```text
Ultra_md_pytest_automation/
├── .github/workflows/qa.yml
├── components/
│   ├── __init__.py
│   ├── catalog_menu.py
│   ├── footer.py
│   ├── header.py
│   ├── search_component.py
│   └── support_chat.py
├── pages/
│   ├── __init__.py
│   ├── cart_page.py
│   ├── catalog_page.py
│   ├── home_page.py
│   ├── navigation.py
│   ├── product_page.py
│   └── promo_page.py
├── tests/
│   ├── test_cart.py
│   ├── test_catalog_filters.py
│   ├── test_catalog_localization.py
│   ├── test_cookie_fixture.py
│   ├── test_footer.py
│   ├── test_header.py
│   ├── test_product_color.py
│   ├── test_product_storage.py
│   ├── test_promo.py
│   ├── test_search.py
│   ├── test_search_bordo.py
│   ├── test_search_negative.py
│   ├── test_support_chat.py
│   ├── test_tv_diagonal.py
│   ├── test_tv_diagonal_tags.py
│   └── test_wifi_shortcuts.py
├── docs/
│   ├── defects/
│   │   ├── LOC-001/
│   │   ├── NET-001/
│   │   └── TV-001/
│   ├── portfolio-v1.0.0-draft.md
│   └── test-suites.md
├── .gitignore
├── AGENTS.md
├── README.md
├── allure_reporting.py
├── conftest.py
├── footer_gallery.py
├── pytest.ini
└── requirements.txt
```

</details>

### Locator engineering

The menu contains repeated Wi-Fi labels across sections. During exploration, a page-wide lookup could resolve to multiple links. The [catalog component](components/catalog_menu.py) narrows the search to the active tab, then uses an exact accessible name. Playwright's strict matching keeps ambiguity visible.

```python
self.active_tab = self.menu.locator(".catalog-menu-dialog__tab.active")

def active_shortcut(self, label: str) -> Locator:
    return self.active_tab.get_by_role("link", name=label, exact=True)
```

The [product component](pages/product_page.py) intersects the set of color options with a dynamic title locator. The test separately checks the selected state and actual image load.

```python
def color_option(self, color_name: str) -> Locator:
    return self.color_options.and_(
        self.page.get_by_title(color_name, exact=True)
    )
```

The suite uses CSS state classes such as `.checked` and `.active`, HTML attributes such as `href`, `title` and `src`, and product metadata such as `data-code` and `data-price`. Playwright waits for actionable controls and retries web-first assertions. Some search flows also wait for Alpine initialization via `_x_dataStack`, a dependency on the storefront's implementation.

The [search component](components/search_component.py) deliberately uses `.first` for a matching result. This establishes that a match exists but does not establish uniqueness. The product discovery test also verifies the destination heading.

## Human and AI Contribution

The project follows a human-led, AI-augmented QA engineering approach. The QA Engineer owns the testing strategy, test design, business logic interpretation, engineering decisions and final validation. AI tools assist with analysis, implementation, debugging and documentation, while generated solutions are subject to human review and verification.

| Participant | Contribution |
| --- | --- |
| QA Engineer (Project Owner) | Exploratory testing, risk analysis, test design, business logic analysis, DOM investigation, locator engineering, expected results definition, architectural decisions, defect investigation, code review and test validation |
| ChatGPT | Assistance with risk analysis, test design refinement, architecture discussions, technical analysis and troubleshooting |
| OpenAI Codex | AI-assisted implementation, debugging, refactoring, documentation and GitHub Project management |
| Pytest + Playwright | Automated test execution and assertions |

I reviewed proposed changes, checked behavior in a visible browser and compared screenshots with test output. One example was Google Maps. A trace showed the expected Ultra location with a localized tab title. The revised check verifies the Google Maps destination and the store name across languages. Another example was TalkMe, where a screenshot revealed a separate question form when live chat was unavailable.

The [working agreement](AGENTS.md) records the review and safety constraints. Pytest and Playwright execute deterministic checks without a model, API key or AI service at runtime.

## Technology stack

| Technology | Role |
| --- | --- |
| Python 3.15 · pytest 9.2.0 | Test logic, fixtures, parameters, markers and strict expected failures |
| Playwright 1.65.2 · pytest-playwright 0.10.0 | Synchronous Chromium automation, isolated contexts, screenshots and tracing |
| Allure Pytest 2.16.2 · Allure CLI 2.46.2 | Test results, attachments and standalone HTML reports |
| Java · npm | Run and install the local Allure report generator |
| Git · GitHub Actions | Version history and automated workflow configuration |

## Run locally

Use PowerShell with Git and Python 3.15 installed. If the repository is already open, start with the environment setup and reuse any existing `.venv`.

```powershell
git clone https://github.com/Avaldex/Ultra_md_pytest_automation.git
Set-Location Ultra_md_pytest_automation
```

```powershell
if (-not (Test-Path .\.venv\Scripts\python.exe)) { py -3.15 -m venv .venv }
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m pip check
python -m playwright install chromium
```

For automatic HTML generation, install Java and npm, then install the pinned CLI locally. Raw Allure results are available without the CLI.

```powershell
npm.cmd install --prefix .venv/allure-cli --no-audit --no-fund --ignore-scripts allure-commandline@2.46.2
```

**Start without contacting the store.** Collection verifies test discovery. The two cookie tests exercise Chromium contexts without loading storefront pages.

```powershell
python -m pytest --collect-only -q --strict-markers
python -m pytest tests/test_cookie_fixture.py -v
```

**Live execution requires permission to test the target.** The project uses Ultra.md URLs directly. Live tests may open Google Maps and TalkMe or change an isolated guest cart. They do not place orders, pay, send support messages or request calls.

| Goal | PowerShell command |
| --- | --- |
| Smoke, headless | `python -m pytest -m smoke -v -x` |
| Complete suite, headless | `python -m pytest -m regression -v -rx` |
| Stop regression at the first unexpected failure | `python -m pytest -m regression -v -rx -x` |
| Single test, headed and slowed down | `python -m pytest tests/test_cart.py::test_cart_add_increase_decrease_and_remove --headed --slowmo 500 -v -s` |
| Show a known defect as a failure | `python -m pytest tests/test_tv_diagonal_tags.py -k "55-64" --runxfail -v --tb=short` |
| Rerun only cached failures after resolving the cause | `python -m pytest --lf --lfnf=none -v -x -rx` |

## Reporting and CI

| Artifact | Where to look |
| --- | --- |
| Standalone Allure report | `reports/<run>/html/index.html` |
| Raw Allure data | `reports/<run>/results/` |
| Failure screenshot and trace, when available | `test-results/<run>/<case>/` |
| Four cart checkpoints | Numbered PNGs in the cart test folder |
| Footer review | `test-results/<run>/footer/index.html` with highlighted links and destination screenshots |

To inspect a failed action, use the run directory printed by pytest. Open the relevant trace locally and compare the action log, DOM snapshots and network responses.

```powershell
$trace = Read-Host "Paste the path to trace.zip"
python -m playwright show-trace $trace
```

**Interpreting results.** A strict XFAIL records the known mismatch. An unexpected pass fails the run and prompts a review of the defect. HTTP 403 responses have interrupted longer runs, sometimes on CSS and JavaScript requests even when the page returned HTTP 200. Stop live testing if access is denied. Affected cases require verification after access is restored.

**Validation snapshot.** The 59 cases were exercised across multiple local runs, with 50 passes and 9 expected failures in aggregate. This is not a single uninterrupted regression result. Inventory, third-party widgets and access restrictions can change subsequent outcomes.

The [GitHub Actions workflow](.github/workflows/qa.yml) checks collection and runs the two cookie tests on pull requests and pushes to `main` or `feature/**`. It retains JUnit XML, Allure results, HTML and available browser evidence for seven days.

Both verified hosted runs ([6074815](https://github.com/Avaldex/Ultra_md_pytest_automation/actions/runs/49262880608) and [2e889df](https://github.com/Avaldex/Ultra_md_pytest_automation/actions/runs/49269855639)) collected 59 regression cases and selected five smoke cases during collection. Each executed only the two offline tests, with two passes and one warning. Live smoke and regression are manual options requiring authorization. Neither has a verified hosted run. The workflow has no deployment step.

See the [suite and reporting guide](docs/test-suites.md) for CI usage and artifact handling. Review traces for cookies, request data and private content before sharing them.
