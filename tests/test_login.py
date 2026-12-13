import pytest

from config.config import PASSWORD, USERNAME
from pages.login_page import LoginPage

INVALID_CREDENTIALS = "Username and password do not match any user in this service"


def test_login_valid_credentials(driver):  # TC-LOGIN-001
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login(USERNAME, PASSWORD)

    login_page.wait_until_loaded()
    assert "inventory.html" in driver.current_url


@pytest.mark.parametrize(
    "username,password,expected_error",
    [
        ("invalid_user", "secret_sauce", INVALID_CREDENTIALS),                        # TC-LOGIN-002
        ("standard_user", "wrong_password", INVALID_CREDENTIALS),                     # TC-LOGIN-003
        ("", "secret_sauce", "Username is required"),                                # TC-LOGIN-004
        ("standard_user", "", "Password is required"),                               # TC-LOGIN-005
        ("locked_out_user", "secret_sauce", "Sorry, this user has been locked out."),  # TC-LOGIN-006
        ("", "", "Username is required"),                                            # TC-LOGIN-007
    ],
)
def test_login_invalid(driver, username, password, expected_error):
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login(username, password)

    assert expected_error in login_page.get_error_message()
    assert "inventory.html" not in driver.current_url


def test_password_is_masked(driver):  # TC-LOGIN-008 (ADDED)
    login_page = LoginPage(driver)
    login_page.open()
    login_page.enter_password(PASSWORD)

    assert login_page.get_password_type() == "password"