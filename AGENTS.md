# Ultra_md_pytest_automation

## Working agreement

- Communicate with the user in Russian. Keep updates concise and skip tutorials.
- Write test names, code comments and documentation in English.
- Preserve the existing architecture and working tests. Keep page objects in
  `pages/`, reusable UI components in `components/`, shared fixtures in
  `conftest.py` and scenarios in `tests/`.
- Use the existing `.venv` and the synchronous Playwright API with pytest.
  On Windows, collect tests with
  `.\.venv\Scripts\python.exe -m pytest --collect-only -q`.
- Verify locators against the actual UI or captured DOM. Never invent selectors.
- Use Playwright web-first assertions for UI state. Avoid `time.sleep` unless
  strictly necessary and document the reason for any exception.
- Keep failures visible. Never suppress errors or weaken checks to obtain a pass.
- Run tests only in an authorized environment. Never place real orders,
  make purchases or initiate payments.
- Obtain explicit permission before Git push, merge, reset or file deletion.
- Preserve the existing backlog. Explain the reason for any proposed change.
