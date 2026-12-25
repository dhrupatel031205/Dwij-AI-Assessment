# 🧪 QA Automation Engineer Practical Assignment

### Where bugs get questioned, buttons get investigated, and CSV files are not allowed to lie.

Welcome to my submission for the **Dwij AI QA Automation Engineer Practical Assignment!**

This repository contains two tasks:

1. 🎭 **Playwright UI Automation** – Testing the SauceDemo store because even demo websites deserve proper QA.
2. 🐍 **Python CSV Comparison** – Finding missing records, unexpected records, and mismatches. Basically, detective work for spreadsheets.

The objective wasn't just to make everything green. It was to build something readable, maintainable, reusable, and easy to debug.

**Because a test passing without knowing WHY it passed is just wishful thinking.** 😉

---

## ⚙️ Before We Break Something

A few things you'll need:

- Python 3.10 or newer.
- Internet access for SauceDemo tests.
- A terminal (PowerShell recommended for the commands below).
- Basic patience. Especially when dealing with slow users.

## 🎭 Part 1: SauceDemo UI Automation

We're testing [SauceDemo](https://www.saucedemo.com/), a practice store where everything looks simple until QA gets involved.

### 🚀 Installation & Execution

Open PowerShell in the repository folder and run:

**Step 1: Install dependencies and Chromium**

```powershell
python -m pip install -r requirements.txt
python -m playwright install chromium
```

**Step 2: Configure environment variables**

```powershell
Copy-Item .env.example .env
```

**Step 3: Run the entire test suite**

```powershell
python -m pytest
```

That's it! Three steps between you and a potentially interesting test report.

Pytest reports each test as `PASSED` or `FAILED` and logs the results it actually checked.

For example:

- Login tests verify successful and unsuccessful authentication.
- Sorting prints product names and prices in a neat terminal table. Raw number lists have had their time.
- Checkout reports item total, tax, final total, and confirmation message.
- Failed tests save screenshots in `test-results/`.

**Important:** Copy `.env.example` to `.env` only during initial setup. If you've already configured `.env`, don't overwrite it. Your settings deserve some respect.

### 🎯 Run Individual Test Scenarios

Not interested in running the entire suite? No problem. We believe in targeted testing, not unnecessary drama.

**Login testing**

```powershell
python -m pytest "tests/task1_tests/test_login.py::test_login_data_driven" -v
```

**Product sorting**

```powershell
python -m pytest "tests/task1_tests/test_inventory.py::test_sorting_by_configured_option" -v
```

**Checkout workflow**

```powershell
python -m pytest "tests/task1_tests/test_checkout.py::test_checkout_totals" -v
```

**Slow user testing**

```powershell
python -m pytest "tests/task1_tests/test_slow_user.py::test_slow_user" -v
```

### 🔐 Login Testing: Trust Nobody

The login scenario is data-driven and covers three cases:

| User | Expected result |
|---|---|
| `standard_user` | < succeeds |
| `locked_out_user` | Access denied |
| Incorrect password | Authentication error |

The login test uses parameterization, so one test function handles multiple scenarios.

Want to see the available parameter IDs?

```powershell
python -m pytest "tests/task1_tests/test_login.py::test_login_data_driven" --collect-only -q
```

Run only the standard user scenario:

```powershell
python -m pytest "tests/task1_tests/test_login.py::test_login_data_driven[standard-user]" -v
```

One test function, multiple scenarios. Less duplication, more coverage.

### 👀 Want to Watch the Browser Work?

By default, Playwright runs headlessly.

Efficient, quiet, and slightly mysterious.

But sometimes you want to see whether the browser is actually doing what you told it to do.

Edit your `.env` file:

```env
HEADLESS=false
SLOW_MO_MS=2000
```

Now run:

```powershell
python -m pytest "tests/task1_tests/test_checkout.py::test_checkout_totals" -v
```

You can watch the browser click, type, navigate, and verify things.

It's almost like having an obedient intern who never asks for coffee.

To return to normal headless execution, change:

```env
HEADLESS=true
```

### 🔧 Configuration

All settings are loaded from `.env` through `config/settings.py`.

| Variable | Default | Purpose |
|---|---|---|
| `BASE_URL` | SauceDemo URL | Application URL |
| `BROWSER` | `chromium` | Browser selection |
| `HEADLESS` | `true` | Run without visible browser |
| `SLOW_MO_MS` | `2000` | Delay between visible browser actions |
| `SAUCE_STANDARD_USERNAME` | From `.env` | Standard user |
| `SAUCE_LOCKED_OUT_USERNAME` | From `.env` | Locked-out user |
| `SAUCE_PERFORMANCE_USERNAME` | From `.env` | Performance-glitch user |
| `SAUCE_PASSWORD` | From `.env` | Valid password |
| `SAUCE_INVALID_PASSWORD` | From `.env` | Incorrect password |
| `SAUCE_LOGIN_CASES` | From `.env` | JSON login scenarios and expected results |
| `SAUCE_INVENTORY_SORT` | `lohi` | Product order: `az`, `za`, `lohi`, or `hilo` |
| `SAUCE_CHECKOUT_PRODUCTS` | JSON list in `.env` | Any number of distinct checkout products |
| `SAUCE_CHECKOUT_FIRST_NAME`, `SAUCE_CHECKOUT_LAST_NAME` | From `.env` | Checkout customer name |
| `SAUCE_CHECKOUT_POSTAL_CODE` | From `.env` | Checkout postal code |

Supported browsers:

- Chromium
- Firefox
- WebKit

Install the selected browser through Playwright before running tests with it.

Task 1 test inputs are read from `.env`. Edit `SAUCE_LOGIN_CASES` to add, remove,
or change login scenarios; its `username_env` and `password_env` fields refer to
the credential variables above. Change `SAUCE_INVENTORY_SORT` to select the
inventory order, or add and remove entries in `SAUCE_CHECKOUT_PRODUCTS` without
editing the test files. The checkout total is calculated from every listed product.

For example, add as many distinct products as you want to the JSON list:

```env
SAUCE_CHECKOUT_PRODUCTS='[
  "Sauce Labs Backpack",
  "Sauce Labs Bike Light",
  "Sauce Labs Bolt T-Shirt"
]'
```

All login credentials come from `.env`. The example file contains only SauceDemo's publicly provided practice credentials and an intentionally incorrect password.

The actual `.env` file is ignored by Git, so local credentials aren't committed. Existing environment variables take precedence over values in `.env`.

Missing credentials? Pytest will tell you instead of pretending everything is fine.

### 🧪 What Exactly Are We Testing?

Here's the breakdown:

| Scenario | What happens | QA objective |
|---|---|---|
| Login | Valid login, locked account, invalid password | Authentication validation |
| Sorting | Sort products using the order configured in `.env` | Dynamic data verification |
| Checkout | Add configured products, verify cart and totals, complete checkout | End-to-end workflow |
| Slow User | Wait for performance-glitch inventory | Synchronization and wait handling |

**A few implementation details worth mentioning:**

- **Login:** Uses data-driven testing to validate three authentication scenarios.
- **Sorting:** Reads displayed product names and prices, then validates the order selected in `.env` (`az`, `za`, `lohi`, or `hilo`). No hard-coded expected prices.
- **Checkout:** Reads every configured product price directly from the application and verifies their combined total.
- **Cart:** Verifies cart badge, item total, tax-inclusive total, and checkout confirmation.
- **Slow User:** Uses condition-based waiting with a maximum timeout of 15 seconds.
- **Isolation:** Every test gets a fresh browser context and independent test data.

The idea is simple: test what the application actually displays, not what we hope it displays.

### 🛡️ Locators, Waits & Failure Evidence

Because XPath depending on five nested divs is nobody's idea of a good time.

**Locators**

The page objects primarily use SauceDemo's `data-test` attributes because they directly identify application elements and are less dependent on page layout.

A few headings use stable visible text or CSS classes where suitable `data-test` attributes aren't available.

**Waiting strategy**

- Playwright automatically waits for elements to become actionable.
- `expect` assertions wait for the expected page state.
- Slow-user inventory gets up to 15 seconds.
- No fixed sleeps.

**Failure evidence**

When a test fails after page creation, a full-page screenshot is saved under:

```text
test-results/
```

We don't just report bugs.

**We bring receipts.** 📸

---

## 🐍 Part 2: CSV Record Comparison

Now let's move from browser bugs to spreadsheet drama.

Sometimes records go missing. Sometimes unexpected records appear. And sometimes two values look different but are actually the same.

Sounds like a job for Python.

### 🧠 The Main Function

The function:

```python
compare_records(expected, actual, key)
```

Lives inside:

```text
data_comparison/compare_records.py
```

It compares two datasets and returns a dictionary containing three categories:

| Category | Meaning |
|---|---|
| `missing` | Records expected but missing from actual data |
| `unexpected` | Records present in actual data but absent from expected data |
| `mismatched` | Records that exist in both datasets but have different values |

The function doesn't print anything. It returns structured results.

Why?

Because comparison logic and report presentation should have separate responsibilities.

**Additional helpers:**

- `load_csv` – Reads CSV files.
- `format_report` – Converts comparison results into readable output.

### 🚀 Run the CSV Comparison

The assignment's sample files are:

```text
data/expected.csv
data/actual.csv
```

Run the comparison:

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

Let's investigate:

| Record | Result | Explanation |
|---|---|---|
| P1001 | ✅ Match | `1500.00` and `1500` are numerically equal |
| P1002 | ✅ Match | Text case and numeric formatting are ignored |
| P1003 | ❌ Mismatch | Premium differs |
| P1004 | 🚨 Missing | Exists only in expected data |
| P1005 | ❌ Mismatch | Status differs |
| P1006 | 🚨 Unexpected | Exists only in actual data |

P1004 apparently decided not to show up for work.

P1006 wasn't invited but showed up anyway.

And P1003 and P1005? They have some explaining to do.

### ⚖️ Comparison Rules

The comparison function handles:

- Different row orders.
- Leading and trailing whitespace.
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

I kept the project separated into logical modules rather than putting everything into one giant Python file.

Here's the structure:

```text
├── config/
│   └── settings.py
│
├── data/
│   ├── expected.csv
│   └── actual.csv
│
├── data_comparison/
│   └── compare_records.py
│
├── pages/
│   └── SauceDemo page objects
│
├── tests/
│   ├── conftest.py
│   │
│   ├── task1_tests/
│   │   ├── test_login.py
│   │   ├── test_inventory.py
│   │   ├── test_checkout.py
│   │   └── test_slow_user.py
│   │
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

Because maintainability matters. And because scrolling through 1,000 lines in a single file isn't my idea of debugging.

- **Config:** Environment-based browser and URL settings.
- **Pages:** Page-specific locators and actions.
- **Task 1 tests:** SauceDemo browser scenarios and assertions.
- **Task 2 tests:** CSV comparison scenarios and assertions.
- **Data comparison:** Independent CSV comparison logic.
- **Test results:** Failure screenshots and evidence.

Each component has its own responsibility.

Easier to understand, easier to debug, and easier to extend.

---

## 🤔 Assumptions

A few decisions made during implementation:

1. SauceDemo's shared public practice password is `secret_sauce`.
2. Checkout products are selected through `SAUCE_CHECKOUT_PRODUCTS`.
3. Product prices are read at runtime rather than hard-coded, and the expected item total is the sum of all selected products.
4. Text keys are trimmed and compared case-insensitively.
5. Numeric values are compared using `Decimal`; other values use trimmed, case-insensitive text comparison.

---

## 🚀 What I'd Improve Next

Nothing is ever truly finished in software.

Especially when QA people are involved. We always find one more thing. 😂

Some improvements I'd consider:

- Integrate the test suite into a CI/CD pipeline.
- Add cross-browser execution for Chromium, Firefox, and WebKit.
- Expand CSV tests for malformed inputs and additional edge cases.
- Generate standardized HTML or JUnit test reports.
- Add more negative and boundary-value scenarios.

Green tests are great. But continuous improvement is better.

---

## 🤖 AI Tool Transparency

Let's be honest. AI was part of the development process.

I used **GitHub Copilot and ChatGPT** during this assignment for assistance with implementation, debugging, and refining the solution.

But here's the important part:

**Using AI to write code doesn't mean outsourcing the understanding of that code.**

I understand the implementation and can:

- Explain the architecture and design decisions.
- Walk through the test scenarios and assertions.
- Explain locators, waits, and parameterized testing.
- Debug issues and investigate failures.
- Modify existing functionality and extend the solution.

I'm completely comfortable discussing the implementation during a technical interview.

After all, AI can help write the tests, but someone still needs to decide whether those tests actually make sense. 😉

---

## 👋 That's a Wrap!

Thanks for reviewing my assignment!

I enjoyed working on both tasks, especially keeping the browser automation maintainable and the CSV comparison independent of UI automation.

I hope the code is as enjoyable to review as it was to build.

**May your builds always be green, your locators always be stable, and your bugs always be reproducible.** 💚

And if something fails?

Well... that's why we have QA.

**— Dhruv Patel**
