# SauceDemo Automation Project

Automated web application tests for [SauceDemo](https://www.saucedemo.com/) using Python, pytest, and Selenium WebDriver. The suite covers login, product inventory, shopping cart, checkout, order completion, and logout, with 50 test cases in total.

Final project for IT-TESTQUA31 (Software Testing & Quality Assurance), University of Cebu South, Inc.

## Tech Stack

- Python 3.14
- pytest, pytest-html
- Selenium WebDriver
- Google Chrome

## Project Structure

```
SauceDemo_Automation_Project/
├── config/          # Base URL and test account settings
├── pages/           # Page Object Model classes (one per page)
├── reports/         # HTML test report (test_report.html)
├── screenshots/     # Screenshots captured on test failure
├── tests/           # Test modules
├── utilities/       # Helper functions
├── conftest.py      # Shared WebDriver fixture and failure screenshot hook
├── pytest.ini       # pytest configuration
└── requirements.txt # Python dependencies
```

## Test Coverage

| Module | File | Test Cases |
|---|---|---|
| A. Login | `tests/test_login.py` | 8 |
| B. Product Inventory | `tests/test_inventory.py` | 14 |
| C. Shopping Cart | `tests/test_cart.py` | 8 |
| D. Checkout Information | `tests/test_checkout.py` | 7 |
| E. Checkout Overview | `tests/test_checkout.py` | 6 |
| F. Order Completion and Logout | `tests/test_order.py`, `tests/test_logout.py` | 7 |
| **Total** | | **50** |

## Setup

1. Clone the repository:

   ```bash
   git clone https://github.com/GazeNab/Pycharm_Automated_Project.git
   cd Pycharm_Automated_Project
   ```

2. Create and activate a virtual environment:

   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   ```

3. Install the dependencies:

   ```bash
   pip install -r requirements.txt
   ```

## Running the Tests

Run the full suite:

```bash
pytest
```

Run one module:

```bash
pytest tests/test_cart.py -v
```

Generate the HTML report:

```bash
pytest --html=reports/test_report.html --self-contained-html
```

Open `reports/test_report.html` in a browser to view the results. Screenshots of any failed test are saved to `screenshots/`.

## Test Accounts

The tests use the accounts listed on the SauceDemo login page:

- `standard_user` / `secret_sauce`
- `locked_out_user` / `secret_sauce` (used for negative login tests)
- `invalid_user` (used for negative login tests)

## Notes

- Chrome's password breach warning is disabled in the `driver` fixture in `conftest.py`, so it does not interrupt the `secret_sauce` login.
- Each test resets the app state through the burger menu where needed, so tests do not depend on each other.
- The suite uses explicit waits, not fixed sleeps.