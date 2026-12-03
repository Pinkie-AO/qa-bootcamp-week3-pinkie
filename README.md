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

```
venv\Scripts\activate
```

Install the packages:

```bash
pip install -r requirements.txt
```

## Run the tests

```bash
pytest
```

The number and outcome of tests will depend on the exercises completed. Some Day 13 data-quality tests are expected to fail because they expose existing database violations. Because `pytest.ini` puts `src` on the path, your tests can import the code directly:

```python
from chatbot import ask, all_answers
from agent import run_agent
```

## Day 12 - SQL and Python Practice

- `sql/data-quality.sql`: Contains five SQL queries that check data-quality rules in the shop database.
- `python_basics/`: Contains practice scripts covering Python dictionaries, functions and conditionals.
- `src/profile_validator.py`: Recreates the profile notification validator in Python and handles missing settings or notifications safely.

## Day 13 - Pytest and API Testing

### Running the tests

Activate the virtual environment and run all tests:

```bash
pytest -v -s
```

Run an individual test file:

```bash
pytest tests/test_api.py -v
```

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

### Running the tests

- Run `pytest` to execute the regression tests in `tests/`.
- Run `pytest experiments/` to execute the chatbot evaluation experiments from Day 14.

### Day 14 test files

- `experiments/test_chatbot_rules.py`: Evaluates chatbot responses using rule-based checks, similarity scoring and repeated runs.
- `tests/test_agent.py`: Tests the support agent's tool selection, arguments, order statuses and number of tool calls.

Some support agent tests are expected to fail because they expose intentional defects in the mock agent, including incorrect tool selection, arguments and unintended changes to order statuses.