# TV-001 — TV diagonal shortcuts open the unfiltered catalog

**Status** Open · **Severity** Medium · **Reproduced** 2026-12-13

Windows, Chromium, desktop catalog menu with the interface set to Romanian.
I track this observation in [portfolio issue #1](https://github.com/Avaldex/Ultra_md_pytest_automation/issues/1). Its status reflects this independent QA project and does not indicate acknowledgment by the storefront owner.

## Steps to reproduce

1. Open [Ultra](https://ultra.md/) in Romanian and expand the product catalog.
2. Hover over **Televizoare, Audio, Foto**.
3. Under **Diagonala televizoarelor**, click `55* - 64*`.
4. Compare the screen sizes in the product titles with the selected range.

**Expected** — Every listed TV has a diagonal between 55 and 64 inches inclusive.

**Actual** — The [general TV catalog](https://ultra.md/televizoare-si-accesorii/televizoare)
opens with zero diagonal checkboxes selected. The first three TVs measure
116, 77 and 85 inches. All five shortcuts share the same href and destination.
The underlying cause has not been confirmed.

| Menu shortcut | Outside the range on page 1 |
| --- | ---: |
| `24* - 27*` | 60 of 60 |
| `28* - 38*` | 59 of 60 |
| `49* - 54*` | 57 of 60 |
| `55* - 64*` | 52 of 60 |
| `64* și mai mult` | 14 of 60 |

Counts reflect the observed inventory. The test checks each size independently
of product order or count. Both ranges mentioning 64 include that endpoint.

**Workaround** — Select individual sizes under **Diagonala ecranului (inch)**
and click **Aplică**.

## Evidence

![TV diagonal shortcuts in the catalog menu](menu.png)

![TV results after selecting the 55 to 64 inch shortcut](results.png)

## Automated reproduction

From the repository root with the virtual environment active, run

```powershell
python -m pytest tests/test_tv_diagonal_tags.py -k "55-64" --headed --slowmo 500 --runxfail -v --tb=short
```

Omit `-k "55-64"` to reproduce all five cases. The demonstration exits with
a failure while the defect is present and retains screenshots and traces under
`test-results/`. In normal runs only a confirmed range mismatch is marked
XFAIL. An unexpected pass fails the suite until the corresponding mark is
removed. Navigation, parsing and other assertion failures remain errors.
