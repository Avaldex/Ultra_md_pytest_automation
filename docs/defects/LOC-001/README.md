# LOC-001 — Russian Wi-Fi adapter label when the catalog language is set to Romanian

**Status** Open · **Severity** Minor · **Type** Localization

**Reproduced** 2026-12-13 on Windows with Chromium, desktop layout, Romanian (RO).

[Portfolio issue #3](https://github.com/Avaldex/Ultra_md_pytest_automation/issues/3) tracks this label separately from the reversed shortcuts in [NET-001](../NET-001/README.md).

The office equipment menu mixes Russian and Romanian. Romanian-speaking
shoppers may have difficulty identifying the adapter category. The link
opens the correct [Wi-Fi adapters page](https://ultra.md/internet-si-retea/adaptoare-wi-fi).

## Steps to reproduce

1. Open [Ultra](https://ultra.md/) and select **RO**.
2. Open **Catalogul de produse**.
3. Hover over **Echipamente pentru birou**.
4. Under **Internet și rețea**, inspect the link below **Amplificatoare Wi-Fi**.

| Expected label | Actual label |
| --- | --- |
| Adaptoare Wi-Fi | Wi-Fi адаптеры |

The document language is `ro`. The destination heading reads
`Adaptoare Wi-Fi`. The catalog scan found no other Cyrillic text.

## Evidence

![RO selected and Wi-Fi адаптеры displayed under Internet și rețea](romanian-menu.png)

## Regression coverage

[Localization tests](../../../tests/test_catalog_localization.py) check the
specific shortcut and scan the text of all loaded catalog tabs for Cyrillic.
Run both from the repository root with the virtual environment active.

```powershell
python -m pytest tests/test_catalog_localization.py -v --headed --slowmo 500 --runxfail --tb=short
```

Both tests reproduced LOC-001. In normal runs, only the known label triggers
an expected failure. Additional Cyrillic text fails the scan. After the fix,
strict XPASS flags the tests for review and removal of the expected-failure mark.
