import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from config.config import USERNAME, PASSWORD, BASE_URL


@pytest.fixture
def logged_in(driver):
    login = LoginPage(driver)
    login.open()
    login.login(USERNAME, PASSWORD)
    inventory = InventoryPage(driver)
    inventory.wait_until_loaded()
    return inventory


# TC-ORD-004: Mo test if sogout sa web
def test_logout_returns_to_login(driver, logged_in):
    logged_in.logout()
    login = LoginPage(driver)
    assert login.is_visible(LoginPage.LOGIN_BUTTON)


# TC-ORD-005: Mo test if maka access after logout
def test_access_inventory_after_logout(driver, logged_in):
    logged_in.logout()
    login = LoginPage(driver)
    assert login.is_visible(LoginPage.LOGIN_BUTTON)
    driver.get(BASE_URL + "inventory.html")
    assert "You can only access '/inventory.html' when you are logged in." in login.get_error_message()