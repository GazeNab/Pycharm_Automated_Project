# SauceDemo Automation Project

Automated web application tests for [SauceDemo](https://www.saucedemo.com/) using Python, pytest, and Selenium WebDriver. The suite contains 58 test cases covering login, product inventory, shopping cart, checkout, order completion, and logout.

Final project for IT-TESTQUA31 (Software Testing & Quality Assurance), University of Cebu South, Inc.

## Tech Stack

- Python 3.14
- pytest, pytest-html
- Selenium WebDriver
- Google Chrome

## Project Structure

```
SauceDemo_Automation_Project/
├── config/          # Base URL, test account, and browser settings
├── pages/           # Page Object Model classes (one per page)
├── reports/         # HTML test report (test_report.html)
├── screenshots/     # Screenshots saved when a test fails
├── tests/           # Test modules
├── utilities/       # helpers.py (parse_price) and flows.py (login and checkout helpers)
├── conftest.py      # Shared WebDriver fixture and failure screenshot hook
├── pytest.ini       # pytest configuration
└── requirements.txt # Python dependencies
```

## Test Coverage

| Module | File | Test Cases |
|---|---|---|
| Login | `tests/test_login.py` | 10 |
| Product Inventory | `tests/test_inventory.py` | 17 |
| Shopping Cart | `tests/test_cart.py` | 9 |
| Checkout Information | `tests/test_checkout.py` | 8 |
| Checkout Overview | `tests/test_checkout.py` | 7 |
| Order Completion and Logout | `tests/test_order.py`, `tests/test_logout.py` | 7 |
| **Total** | | **58** |

## Setup

1. Clone the repository:

   ```bash
   git clone https://github.com/GazeNab/Pycharm_Automated_Project.git
   cd Pycharm_Automated_Project
   ```

2. Create and activate a virtual environment:

   ```powershell
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   ```

3. Install the dependencies:

   ```powershell
   pip install -r requirements.txt
   ```

## Running the Tests

Run the full suite:

```powershell
pytest -v
```

Run one module:

```powershell
pytest tests/test_cart.py -v
```

Generate the HTML report:

```powershell
pytest --html=reports/test_report.html --self-contained-html
```

Open `reports/test_report.html` in a browser to view the results. Screenshots of failed tests are saved to `screenshots/`.

## Test Accounts

Most tests use `standard_user`. Targeted tests use the other accounts listed on the SauceDemo login page. All accounts use the password `secret_sauce`.

| Account | Used for |
|---|---|
| `standard_user` | Main scenarios |
| `locked_out_user` | Negative login test |
| `problem_user` | Account-specific tests |
| `performance_glitch_user` | Account-specific login test |
| `error_user` | Account-specific tests |
| `visual_user` | Account-specific tests |

The other accounts do not always behave like `standard_user`. Some tests pass on these accounts, and manual testing found defects on them. These are recorded in the Defect/Bug Report.

## Notes

- Chrome's password breach warning is turned off in the `driver` fixture in `conftest.py`, so it does not interrupt logins with `secret_sauce`.
- Tests use explicit waits (`WebDriverWait`), not fixed sleeps.