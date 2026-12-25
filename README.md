# QA Automation Engineer Practical Assignment

This repository contains both parts of the Dwij AI QA Automation Engineer assignment:

1. Playwright UI automation for the public SauceDemo practice store.
2. A Python function that compares expected and actual CSV records.

## Requirements

- Python 3.10 or newer
- Internet access for the SauceDemo tests

## Part 1: SauceDemo UI tests

### Install and run

From the repository folder, prepare the environment and run all tests with these three PowerShell command lines:

```powershell
python -m pip install -r requirements.txt; python -m playwright install chromium
Copy-Item .env.example .env
python -m pytest
```

Pytest reports each test as `PASSED` or `FAILED` and logs the result it checked. For example, the checkout test reports the item total, tax, final total, and confirmation message. Failed tests save a screenshot in `test-results/`.

Copy `.env.example` to `.env` once when setting up the project. If `.env` already exists and has your settings, do not run the copy command again because it replaces that file.

### Run one scenario at a time

Run any one of these commands from the repository folder:

```powershell
python -m pytest "tests/test_saucedemo.py::test_login_data_driven" -v
python -m pytest "tests/test_saucedemo.py::test_sorting_low_to_high" -v
python -m pytest "tests/test_saucedemo.py::test_checkout_totals" -v
python -m pytest "tests/test_saucedemo.py::test_slow_user" -v
```

The login scenario is data-driven and runs three cases: `standard_user`, `locked_out_user`, and an incorrect password. To run one of those cases only, first list its parameter IDs:

```powershell
python -m pytest "tests/test_saucedemo.py::test_login_data_driven" --collect-only -q
```

Then add the desired ID in brackets, for example:

```powershell
python -m pytest "tests/test_saucedemo.py::test_login_data_driven[standard-user]" -v
```

### Watch the browser

Tests run headlessly by default. Configuration is loaded from the root `.env` file. To watch a single UI scenario, edit `.env` to set `HEADLESS=false` and `SLOW_MO_MS=2000`, then run:

```powershell
python -m pytest "tests/test_saucedemo.py::test_checkout_totals" -v
```

`SLOW_MO_MS` controls the delay between Playwright actions when the browser is visible. Increase it if you want the actions to move more slowly. To return to the default headless behavior in that PowerShell window:
change `HEADLESS` back to `true` in `.env`.

### Configuration

Settings are read from `.env` by `config/settings.py`. UI tests require the credential settings. To create your local settings file, copy the example and edit it:

```powershell
Copy-Item .env.example .env
```

The real `.env` file is ignored by Git so local settings do not get committed. Existing environment variables take precedence over values in `.env`.

- `BASE_URL` (default: `https://www.saucedemo.com`)
- `BROWSER` (default: `chromium`; supported values: `chromium`, `firefox`, `webkit`)
- `HEADLESS` (default: `true`)
- `SLOW_MO_MS` (default: `2000`; only applied to visible runs)
- `SAUCE_STANDARD_USERNAME`, `SAUCE_LOCKED_OUT_USERNAME`, `SAUCE_PERFORMANCE_USERNAME`
- `SAUCE_PASSWORD`, `SAUCE_INVALID_PASSWORD`

All login usernames and passwords used by the UI tests come from these `.env` entries. The example contains only the public practice credentials provided by SauceDemo and an intentionally incorrect password for the negative login test. The credential settings are required; pytest reports a clear error if one is missing.

Install the selected browser with Playwright before selecting a browser other than Chromium.

### Test scenarios

- **Login:** verifies a successful standard-user login, the locked-out error, and the invalid-credentials error using one parameterized test.
- **Sorting:** sorts prices from low to high, reads the displayed prices, and compares them with their ascending order. Expected prices are not hard-coded.
- **Checkout:** reads the prices of two selected products from the page, adds them to the cart, checks the badge, enters checkout details, checks item total and item total plus displayed tax, and completes checkout.
- **Slow user:** verifies that the performance-glitch user's product list becomes visible. It uses a condition-based wait, not a fixed sleep.

The tests create a fresh browser context and their own test data for each run, so they can run independently and in any order.

### Locators, waits, and failure evidence

The page objects use SauceDemo `data-test` attributes for controls and product details because these selectors identify application elements directly and are less dependent on page layout. A few page headings use their stable visible text/class where SauceDemo does not provide a `data-test` attribute.

Playwright actions auto-wait for elements to be actionable. The tests also use Playwright `expect` checks to wait for visible page state; the slow-user inventory check allows up to 15 seconds for its product list. There are no fixed sleeps. When a test fails after the page is created, a full-page screenshot is saved under `test-results/`.

## Part 2: Compare CSV records

The function `compare_records(expected, actual, key)` is in `data_comparison/compare_records.py`. It returns a dictionary with `missing`, `unexpected`, and `mismatched` entries; it does not print. `load_csv` reads CSV files, and `format_report` is a separate helper for readable output.

The assignment's sample files are `data/expected.csv` and `data/actual.csv`. From the repository folder, run the sample comparison with:

```powershell
python -m data_comparison.compare_records
```

The focused tests for the sample result and duplicate-key error can be run with:

```powershell
python -m pytest tests/test_compare_records.py -v
```

### Sample output

```text
Missing: P1004
Unexpected: P1006
Mismatched:
- P1003 | premium: expected 980.00, actual 890.00
- P1005 | status: expected Active, actual Cancelled
```

- `P1004` is missing because it appears only in the expected file.
- `P1006` is unexpected because it appears only in the actual file.
- `P1003` has a different premium.
- `P1005` has a different status.
- `P1001` is not a mismatch: `1500.00` and `1500` are numerically equal, and status letter case is ignored.
- `P1002` is not a mismatch: holder letter case is ignored, and `2200.50` and `2200.5` are numerically equal.

The function ignores row order, trims and case-folds text values, compares valid numeric values as `Decimal`, and raises a `ValueError` naming a duplicate key in either input. It also raises a clear `KeyError` if a row does not contain the requested key column. Keys are trimmed and matched without case sensitivity.

## Project structure

```text
config/                 Environment-based browser and URL settings
.env.example            Safe template for local environment settings
data/                   Assignment's expected and actual sample CSV files
data_comparison/        CSV loader, comparison function, and report formatter
pages/                  SauceDemo page objects and their locators/actions
tests/                  Independent UI and data-comparison tests
pytest.ini              Pytest discovery and live log settings
requirements.txt        Python test dependencies
```

Page objects keep screen-specific locators and actions together. Tests describe the scenario and its checks, while the data-comparison code stays independent of browser automation.

## Assumptions

- The public SauceDemo shared password is `secret_sauce`, as shown on the practice login page.
- The checkout scenario uses Sauce Labs Backpack and Sauce Labs Bike Light; their prices are read from the page at runtime.
- A text key is trimmed and compared case-insensitively, consistent with the text-comparison rule.
- Values that can be parsed as numbers are compared numerically; other values are treated as trimmed, case-insensitive text.

## Possible improvements

- Run the suite in a CI pipeline and add browser-matrix runs.
- Add tests for more malformed CSV inputs and additional comparison edge cases.
- Add a standard test report format for CI.

## AI tool use

This assignment was completed with Github Copilot and ChatGPT. (Be Honest but I can able to explain it and update it if needed.)