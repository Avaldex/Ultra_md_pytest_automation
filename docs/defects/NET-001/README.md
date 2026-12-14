# NET-001 — Wi-Fi amplifier and adapter shortcuts are reversed

**Status** Open · **Severity** Medium · **Type** Catalog navigation

Reproduced on 2026-12-13 in Chromium on Windows with the desktop interface set to Romanian.

[Portfolio issue #2](https://github.com/Avaldex/Ultra_md_pytest_automation/issues/2) tracks both directions of the shortcut swap.

## Steps to reproduce

1. Open [Ultra](https://ultra.md/) in Romanian and open **Catalogul de produse**.
2. Hover over **Computere și Laptopuri**.
3. Under **Internet și rețea**, click **Amplificatoare Wi-Fi**.
4. Compare the address and page heading with the selected shortcut.
5. Repeat from the home page with **Adaptoare Wi-Fi**.

## Expected and observed results

Each shortcut should open the category named by its label. Both destinations
return successful HTTP responses, but each link points to the opposite category.

| Shortcut | Expected destination | Actual destination and heading |
| --- | --- | --- |
| Amplificatoare Wi-Fi | [Amplifiers](https://ultra.md/internet-si-retea/amplificatoare-wi-fi) | [Adaptoare Wi-Fi](https://ultra.md/internet-si-retea/adaptoare-wi-fi) |
| Adaptoare Wi-Fi | [Adapters](https://ultra.md/internet-si-retea/adaptoare-wi-fi) | [Amplificatoare Wi-Fi](https://ultra.md/internet-si-retea/amplificatoare-wi-fi) |

Shoppers following either shortcut see the wrong product category.
The direct category links above provide a workaround. The office equipment
menu has a separate [localization defect](../LOC-001/README.md).

## Evidence

The screenshots show the destination headings. They do not capture the initial hover or click. The [regression check](../../../tests/test_wifi_shortcuts.py) reads the shortcut's `href` before clicking and verifies the final URL and heading afterward. A misleading hover target alone would not reproduce the documented swap.

![Adapters page after clicking Amplificatoare Wi-Fi](from-amplifiers.png)

![Amplifiers page after clicking Adaptoare Wi-Fi](from-adapters.png)

## Automated reproduction

Run the [two cases](../../../tests/test_wifi_shortcuts.py) from the project root.

```powershell
python -m pytest tests/test_wifi_shortcuts.py -v --headed --slowmo 500 --runxfail --tb=short
```

Normal runs mark only the confirmed swap as XFAIL. Each case checks the link
target, final URL and heading. An unexpected pass fails the suite for review.
