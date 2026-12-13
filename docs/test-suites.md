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
