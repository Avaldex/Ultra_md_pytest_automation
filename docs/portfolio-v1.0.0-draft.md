# Portfolio v1.0.0 — AI-Augmented QA Automation for E-commerce

**Draft release notes · Unpublished**

Two Wi-Fi shortcuts returned HTTP 200 and still led shoppers to the wrong categories. This independent QA portfolio for Ultra.md, a retailer based in Moldova, shows how to check the selected link, final URL and page heading together. The project has no official affiliation with Ultra.md.

## What to review

- **Automation.** Python, pytest and Playwright drive Chromium through Page Objects, reusable components and isolated browser contexts. The suite contains 59 cases from 27 functions across 16 test modules. Five smoke cases are included in regression.
- **Business checks.** Tests verify selected variants, product codes, image loading and cart totals as quantity changes from one to two and back to one. The cart journey ends before checkout.
- **Defect management.** Nine strict expected-failure cases reproduce three documented findings. Unexpected passes trigger review. Unrelated errors remain visible.
- **Diagnostics.** Failure screenshots, Playwright traces, a footer review gallery and Allure reports support investigation.
- **Human review.** I explored the storefront, defined expected results and reviewed browser evidence. ChatGPT assisted with scenario design. Codex assisted with implementation, debugging and documentation. The tests run without an AI service.

## Open findings

| Issue | Observed behavior | Cases |
| --- | --- | ---: |
| [TV-001](https://github.com/Avaldex/Ultra_md_pytest_automation/issues/1) | Five size shortcuts returned TVs outside the selected range. | 5 |
| [NET-001](https://github.com/Avaldex/Ultra_md_pytest_automation/issues/2) | Two Wi-Fi shortcuts opened each other's categories. | 2 |
| [LOC-001](https://github.com/Avaldex/Ultra_md_pytest_automation/issues/3) | The Romanian catalog displayed a Russian adapter label. | 2 |

## Validation and limits

Local Chromium runs recorded 50 passes and nine expected failures in aggregate. HTTP 403 responses interrupted longer runs. A single uninterrupted regression run remains unverified.

## Continuous integration

GitHub Actions [run 49262880608](https://github.com/Avaldex/Ultra_md_pytest_automation/actions/runs/49262880608) and [run 49269855639](https://github.com/Avaldex/Ultra_md_pytest_automation/actions/runs/49269855639) each collected both suites, executed two offline isolation tests with two passes and one warning, generated Allure HTML and uploaded artifacts. Live smoke and regression require explicit authorization. CI does not deploy software.

Cross-browser coverage, automated discount arithmetic and independent verification of business prices remain future work.

[Coverage matrix](https://github.com/Avaldex/Ultra_md_pytest_automation#test-coverage-matrix) · [Local setup](https://github.com/Avaldex/Ultra_md_pytest_automation#run-locally) · [Reporting guide](https://github.com/Avaldex/Ultra_md_pytest_automation/blob/main/docs/test-suites.md)
