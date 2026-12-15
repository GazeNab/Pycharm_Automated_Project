import pytest
from utilities.flows import login_as
from config.config import PASSWORD, USERNAME
from pages.login_page import LoginPage

INVALID_CREDENTIALS = "Username and password do not match any user in this service"


def test_login_valid_credentials(driver):  # TC-LOGIN-001: If valid ang credentials
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login(USERNAME, PASSWORD)

    login_page.wait_until_loaded()
    assert "inventory.html" in driver.current_url


@pytest.mark.parametrize(
    "username,password,expected_error",
    [
        ("invalid_user", "secret_sauce", INVALID_CREDENTIALS),                        # TC-LOGIN-002: If invalid ang username
        ("standard_user", "wrong_password", INVALID_CREDENTIALS),                     # TC-LOGIN-003: If sayop ang password
        ("", "secret_sauce", "Username is required"),                                # TC-LOGIN-004: If walay username
        ("standard_user", "", "Password is required"),                               # TC-LOGIN-005: If walay password
        ("locked_out_user", "secret_sauce", "Sorry, this user has been locked out."),  # TC-LOGIN-006: If ma locked out ang user
        ("", "", "Username is required"),                                            # TC-LOGIN-007: If walay username ug password
    ],
)
def test_login_invalid(driver, username, password, expected_error):
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login(username, password)

    assert expected_error in login_page.get_error_message()
    assert "inventory.html" not in driver.current_url


def test_password_is_masked(driver):  # TC-LOGIN-008: If naka mask ang password
    login_page = LoginPage(driver)
    login_page.open()
    login_page.enter_password(PASSWORD)

    assert login_page.get_password_type() == "password"

def test_login_fields_empty_on_load(driver):  # TC-LOGIN-009 (ADDED): If empty ang fields on visit
    login_page = LoginPage(driver)
    login_page.open()

    assert login_page.get_username_value() == ""
    assert login_page.get_password_value() == ""

def test_slow_account_reaches_inventory(driver):  # TC-LOGIN-010: Using sa performance glitch user
    inventory = login_as(driver, "performance_glitch_user")
    assert inventory.get_title() == "Products"