# QA Bootcamp: Week 3 starter

This is your starting point for Week 3. Create your own copy with **Use this template**, then clone your copy.

## What's in here

| Folder | What it's for |
|---|---|
| `data/` | `shop.db`, a SQLite database for an online hardware shop (customers, products, orders, order_items). |
| `sql/` | Your SQL queries go here. |
| `python_basics/` | Your Python practice scripts go here. |
| `src/` | Code you will test: `chatbot/` (a returns-policy chatbot) and `agent/` (a customer-support agent). Treat both as black boxes: test them through their functions and don't read their code. |
| `tests/` | Your pytest tests. `test_setup.py` checks your environment is ready. |

## You need

Python 3.9 or newer. Check with `python3 --version` (on Windows: `python --version`).

## Set up

Create a virtual environment in the project folder:

```bash
python3 -m venv venv
```

Activate it.

Mac or Linux:

```bash
source venv/bin/activate
```

Windows:

```bash
venv\Scripts\activate
```

Install the packages:

```bash
pip install -r requirements.txt
```

## Run the tests

Run the complete regression suite:

```bash
pytest -v -rx
```

Run an individual test file:

```bash
pytest tests/test_api.py -v
```

Run the Day 14 chatbot experiments separately:

```bash
pytest experiments/ -v
```

The `-rx` option displays the reasons for expected failures (XFAIL).

Tests marked with `pytest.mark.xfail(strict=True)` are known defects that are still being checked. The assertions are retained rather than weakened. Strict mode makes an unexpected pass (XPASS) fail the test run, prompting us to review whether the defect has been fixed and whether the marker should be removed.

Because `pytest.ini` puts `src` on the path, tests can import the code directly:

```python
from chatbot import ask, all_answers
from agent import run_agent
```

## Day 12 - SQL and Python Practice

- `sql/data-quality.sql`: Contains five SQL queries that check data-quality rules in the shop database.
- `python_basics/`: Contains practice scripts covering Python dictionaries, functions and conditionals.
- `src/profile_validator.py`: Recreates the profile notification validator in Python and handles missing settings or notifications safely.

## Day 13 - Pytest and API Testing

### Test files

- `tests/test_pytest_basics.py`: Covers basic pytest assertions and parametrized tests.
- `tests/test_profile_validator.py`: Tests notification settings, including missing and disabled settings.
- `tests/test_api.py`: Tests the Toolshop products API status code and product count.
- `tests/test_cart.py`: Tests adding a product to a cart and verifying the cart contents.
- `tests/test_shop_data.py`: Automates the first two SQL data-quality rules: orders must reference existing customers, and customer email addresses must be unique.
- `tests/conftest.py`: Provides reusable fixtures for API cart creation and cleanup, and SQLite database connections.

### API practice

- `python_basics/api_request.py`: Sends a GET request to the Toolshop products API and displays the response status and total products.

### Expected data-quality failures

The tests in `test_shop_data.py` are expected to fail while the database contains violations:

- Rule 1: Three orders reference customers that do not exist.
- Rule 2: Two duplicate customer email groups were found.

These failures demonstrate that the automated tests successfully identify existing data-quality problems.

## Day 14 - Chatbot and Agent Evaluation

### Day 14 test files

- `experiments/test_chatbot_rules.py`: Evaluates chatbot responses using rule-based checks, similarity scoring and repeated runs.
- `tests/test_agent.py`: Tests the support agent's tool selection, arguments, order statuses and number of tool calls.

Some support agent tests expose known defects in the mock agent, including incorrect tool selection, arguments and unintended changes to order statuses. These cases are documented with strict expected-failure markers in the regression suite.

## Day 15 - Capstone Testing and Regression Suite

### Capstone test areas

The Day 15 capstone focuses on two areas:

- **Area A- Toolshop API:** Tests adding products to a cart and checking that the cart stores the correct product and quantity.
- **Area C- Returns chatbot:** Tests standard-item returns, power-tool return periods and Final Sale restrictions through the chatbot's public `ask()` function.

### Day 15 test files

- `tests/test_capstone_api.py`: Tests adding products using quantities 1 and 2, and verifies that the cart contains the correct product and quantity.
- `tests/test_capstone_chatbot.py`: Tests return periods and eligibility conditions for standard items, power tools and Final Sale items.
- `tests/conftest.py`: Supplies the cart fixture, which creates a cart for a test and deletes it during cleanup.

The capstone API tests use a valid product ID obtained from the products API rather than relying on a hard-coded product ID.

### Regression suite and known defects

The full regression suite also includes earlier exercises. Known defects are documented using `pytest.mark.xfail(strict=True)` rather than deleting tests or weakening assertions.

- **Support agent (`tests/test_agent.py`):** Exposes incorrect tool selection, incorrect argument types, failure to update order status and unnecessary tool calls.
- **Returns chatbot (`tests/test_capstone_chatbot.py`):** Repeated identical questions exposed inconsistent responses. The chatbot sometimes omits required unused-item or packaging conditions, gives an inconsistent power-tool return period, or incorrectly allows a Final Sale return.
- **Shop database (`tests/test_shop_data.py`):** Identifies three orders referencing nonexistent customers and two duplicate customer email groups.

Strict expected-failure markers help distinguish known defects from unexpected regressions. If a test unexpectedly passes, strict mode reports XPASS as a failure so the marker can be reviewed.

### Full regression run

Run:

```bash
pytest -v -rx
```

**Latest local full regression run:**

- 38 tests collected
- 26 passed
- 12 expected failures (XFAIL)
- 0 unexpected failures

This was one successful local regression run. It does not establish that the chatbot responses are consistently correct across repeated runs.

**Latest GitHub Actions run:**

- 1 failed
- 25 passed
- 12 expected failures (XFAIL)

The Final Sale chatbot test failed because only 2 out of 5 responses met the expected conditions. A subsequent local chatbot run also exposed an intermittent failure in the standard-item return test.

These failures demonstrate inconsistent chatbot responses. The tests and assertions are retained to make the defects visible rather than weakening them to obtain a passing result.
