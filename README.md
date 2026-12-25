# 🧪 QA Automation Engineer Practical Assignment

**Welcome to the repository where bugs are investigated, buttons are questioned, and CSV files are not allowed to lie.**

This repository contains both parts of the Dwij AI QA Automation Engineer assignment:

1. 🎭 **Playwright UI Automation** – Testing the SauceDemo store because even demo websites deserve proper QA.
2. 🐍 **Python CSV Comparison** – Finding missing records, unexpected records, and mismatches. Basically, a detective agency for spreadsheets.

The goal wasn't just to make tests pass. It was to make them readable, maintainable, reusable, and meaningful.

---

## ⚙️ Before We Break Something

You'll need:

- Python 3.10 or newer
- Internet access for SauceDemo tests
- A little patience (especially with slow users).

## 🎭 Part 1: SauceDemo UI Automation

We're testing [SauceDemo](https://www.saucedemo.com/), a practice store where everything looks simple until QA gets involved.

### 🚀 Installation & Execution

Open PowerShell in the repository folder and run:

```powershell
python -m pip install -r requirements.txt; python -m playwright install chromium
Copy-Item .env.example .env
python -m pytest
```

That's it. Three commands between you and a potentially interesting test report.

Pytest reports each test as `PASSED` or `FAILED` and logs what it actually checked.

For example:
<<<<<<< HEAD
- The sorting test prints product names and prices in a neat terminal table. Raw number lists have had their time.
=======
>>>>>>> 34b357dc3e9416111e4ccd4b1c404ba682cc4628
- Checkout reports item total, tax, final total, and confirmation message.
- Failed tests save screenshots in `test-results/`.
- Tests don't just say something went wrong. They bring photographic evidence. 📸

**Important:** Copy `.env.example` to `.env` only during initial setup. If you've already configured `.env`, don't overwrite it. Your settings deserve some respect.

### 🎯 Run Individual Test Scenarios

Don't want to run the entire suite? No problem. We don't believe in testing everything just because we can.

```powershell
python -m pytest "tests/task1_tests/test_login.py::test_login_data_driven" -v
python -m pytest "tests/task1_tests/test_inventory.py::test_sorting_low_to_high" -v
python -m pytest "tests/task1_tests/test_checkout.py::test_checkout_totals" -v
python -m pytest "tests/task1_tests/test_slow_user.py::test_slow_user" -v
```

### 🔐 Login Testing: Trust Nobody

The login scenario is data-driven and covers three cases:

- `standard_user` – The good citizen who gets access.
- `locked_out_user` – Not today, buddy.
- Incorrect password – Because apparently, `password123` isn't always the answer.

To see the available parameter IDs:

```powershell
python -m pytest "tests/task1_tests/test_login.py::test_login_data_driven" --collect-only -q
```

Run just one case:

```powershell
python -m pytest "tests/task1_tests/test_login.py::test_login_data_driven[standard-user]" -v
```

### 👀 Want to Watch the Browser Work?

By default, tests run headlessly. Efficient, quiet, and slightly mysterious.

But if you want to watch Playwright do its thing:

Edit `.env`:

```env
HEADLESS=false
SLOW_MO_MS=2000
```

Then run:

```powershell
python -m pytest "tests/task1_tests/test_checkout.py::test_checkout_totals" -v
```

Now you can actually watch the browser click, type, navigate, and verify things.

It's almost like having a very obedient intern who never asks for coffee.

To return to headless execution, set `HEADLESS=true` in `.env`.

### 🔧 Configuration

Settings are loaded from `.env` through `config/settings.py`.

| Variable | Default | Purpose |
|---|---|---|
| `BASE_URL` | `https://www.saucedemo.com` | Application URL |
| `BROWSER` | `chromium` | Browser selection |
| `HEADLESS` | `true` | Run without visible browser |
| `SLOW_MO_MS` | `2000` | Delay between visible browser actions |
| `SAUCE_STANDARD_USERNAME` | From `.env` | Standard user |
| `SAUCE_LOCKED_OUT_USERNAME` | From `.env` | Locked-out user |
| `SAUCE_PERFORMANCE_USERNAME` | From `.env` | Performance-glitch user |
| `SAUCE_PASSWORD` | From `.env` | Valid password |
| `SAUCE_INVALID_PASSWORD` | From `.env` | Invalid password |

Supported browsers: `chromium`, `firefox`, `webkit`.

Install the selected browser using Playwright before running tests with it.

All test credentials come from `.env`. The example file contains only SauceDemo's publicly provided practice credentials and an intentionally incorrect password.

The actual `.env` file is ignored by Git. Existing environment variables take precedence over values in `.env`.

Missing credentials? Pytest will tell you instead of pretending everything is fine.

### 🧪 What Exactly Are We Testing?

| Scenario | What happens | QA objective |
|---|---|---|
| Login | Valid login, locked account, invalid password | Authentication validation |
| Sorting | Sort products by price, low to high | Dynamic data verification |
| Checkout | Add two products, verify cart and totals, complete checkout | End-to-end workflow |
| Slow User | Wait for performance-glitch inventory | Synchronization and wait handling |

**A few implementation details:**

- Sorting reads actual displayed prices and compares them with ascending order. No hard-coded expected prices.
- Checkout reads the prices of two selected products directly from the application.
- Cart badge, item total, tax-inclusive total, and confirmation message are verified.
- Slow-user inventory uses condition-based waiting with a maximum timeout of 15 seconds.
- Every test gets a fresh browser context and independent test data.

### 🛡️ Locators, Waits & Evidence

Because XPath that depends on five nested divs is nobody's idea of a good time.

The page objects primarily use SauceDemo's `data-test` attributes because they are stable and directly identify application elements.

A few headings use visible text or stable CSS classes where suitable `data-test` attributes aren't available.

**Waiting strategy:**

- Playwright auto-waits for actionable elements.
- `expect` assertions wait for the expected page state.
- Slow-user inventory gets up to 15 seconds.
- No fixed sleeps.

**Failure evidence:**

When a test fails after page creation, a full-page screenshot is saved under:

```text
test-results/
```

We don't just report bugs. We bring receipts.

---

## 🐍 Part 2: CSV Record Comparison

Now let's move from browser bugs to spreadsheet drama.

The function:

```python
compare_records(expected, actual, key)
```

Lives inside:

```text
data_comparison/compare_records.py
```

It compares two datasets and returns a dictionary containing:

- `missing` – Records expected but nowhere to be found.
- `unexpected` – Records that appeared without an invitation.
- `mismatched` – Records that exist but have different values.

It doesn't print anything. Logic and presentation are kept separate.

Additional helpers:

- `load_csv` – Reads CSV files.
- `format_report` – Converts comparison results into readable output.

### 🚀 Run the CSV Comparison

Sample files:

```text
data/expected.csv
data/actual.csv
```

Run:

```powershell
python -m data_comparison.compare_records
```

Run the focused tests:

```powershell
python -m pytest tests/task2_tests/test_compare_records.py -v
```

### 📊 Sample Output

```text
Missing: P1004
Unexpected: P1006
Mismatched:
- P1003 | premium: expected 980.00, actual 890.00
- P1005 | status: expected Active, actual Cancelled
```

### 🔍 What Happened Here?

| Record | Result | Explanation |
|---|---|---|
| P1001 | ✅ Match | `1500.00` and `1500` are numerically equal |
| P1002 | ✅ Match | Text case and numeric formatting are ignored |
| P1003 | ❌ Mismatch | Premium differs |
| P1004 | 🚨 Missing | Exists only in expected data |
| P1005 | ❌ Mismatch | Status differs |
| P1006 | 🚨 Unexpected | Exists only in actual data |

### 🧠 Comparison Rules

The comparison function handles:

- Different row orders.
- Leading/trailing whitespace.
- Case-insensitive text comparison.
- Numeric comparison using Python's `Decimal`.
- Duplicate keys in either input, raising a descriptive `ValueError`.
- Missing requested key columns, raising a clear `KeyError`.
- Keys trimmed and matched without case sensitivity.

For example:

```text
1500.00 == 1500
2200.50 == 2200.5
ACTIVE == active
```

Different formatting doesn't automatically mean different data.

Because QA should understand the data, not just compare strings and panic.

---

## 📁 Project Structure

```text
├── config/
│   └── settings.py
│
├── data/
│   ├── expected.csv
│   └── actual.csv
│
├── data_comparison/
│   ├── compare_records.py
│   └── ...
│
├── pages/
│   └── SauceDemo page objects
│
├── tests/
│   ├── conftest.py
│   ├── task1_tests/
│   │   ├── test_login.py
│   │   ├── test_inventory.py
│   │   ├── test_checkout.py
│   │   └── test_slow_user.py
│   └── task2_tests/
│       └── test_compare_records.py
│
├── test-results/
│   └── Failure screenshots
│
├── .env.example
├── pytest.ini
├── requirements.txt
└── README.md
```

### 🏗️ Why This Structure?

Because putting everything into one giant Python file is a crime against maintainability.

- **Config:** Environment-based settings.
- **Pages:** Locators and page-specific actions.
- **Task 1 tests:** SauceDemo browser scenarios and assertions.
- **Task 2 tests:** CSV comparison scenarios and assertions.
- **Data comparison:** Independent CSV comparison logic.
- **Test results:** Failure evidence.

Each component has a responsibility. Easier to understand, easier to debug, and easier to extend.

---

## 🤔 Assumptions

A few decisions made during implementation:

1. SauceDemo's shared public practice password is `secret_sauce`.
2. Checkout uses Sauce Labs Backpack and Sauce Labs Bike Light.
3. Product prices are read at runtime rather than hard-coded.
4. Text keys are trimmed and compared case-insensitively.
5. Numeric values are compared numerically using `Decimal`; other values use trimmed, case-insensitive text comparison.

---

## 🚀 What I'd Improve Next

Nothing is ever truly finished in software. QA people especially know this.

Some improvements I'd consider:

- Integrate the test suite into a CI/CD pipeline.
- Add cross-browser execution for Chromium, Firefox, and WebKit.
- Expand CSV tests for malformed inputs and edge cases.
- Generate standardized HTML or JUnit test reports.
- Add more negative and boundary-value scenarios.

---

## 🤖 AI Tool Transparency

Let's be honest. AI was part of the development process.

I used **GitHub Copilot and ChatGPT** during this assignment for assistance with implementation, debugging, and refining the solution.

But here's the important part:

**Using AI to write code doesn't mean outsourcing the understanding of that code.**

I understand the implementation, can walk through the decisions, explain the test scenarios, debug issues, and modify or extend the solution when required.

I'm happy to explain any part of the code during the technical discussion.

After all, AI can help write the tests, but someone still needs to decide whether the tests actually make sense. 😉

---

## 👋 Final Note

Thanks for reviewing my assignment!

I enjoyed working on both parts, especially keeping the automation maintainable and the CSV comparison independent of the UI tests.

**May your builds be green, your locators stable, and your bugs reproducible.** 💚

<<<<<<< HEAD
— Dhruv Patel
=======
— Dhruv Patel
>>>>>>> 34b357dc3e9416111e4ccd4b1c404ba682cc4628
