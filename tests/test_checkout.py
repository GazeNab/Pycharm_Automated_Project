import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.overview_page import OverviewPage
from pages.complete_page import CompletePage
from config.config import USERNAME, PASSWORD


@pytest.fixture
def checkout(driver):
    login = LoginPage(driver)
    login.open()
    login.login(USERNAME, PASSWORD)
    inventory = InventoryPage(driver)
    inventory.wait_until_loaded()
    inventory.add_to_cart("Sauce Labs Backpack")
    inventory.open_cart()
    cart = CartPage(driver)
    cart.checkout()
    page = CheckoutPage(driver)
    page.wait_for_page()
    return page


# TC-CHK-001: Submit valid customer information
def test_submit_valid_customer_information(checkout):
    checkout.fill_info("Jane", "Doe", "12345")
    checkout.continue_checkout()
    checkout.wait_for_overview()


# TC-CHK-002: Submit empty first name
def test_submit_empty_first_name(checkout):
    checkout.fill_info("", "Doe", "12345")
    checkout.continue_checkout()
    assert "Error: First Name is required" in checkout.get_error_message()


# TC-CHK-003: Submit empty last name
def test_submit_empty_last_name(checkout):
    checkout.fill_info("Jane", "", "12345")
    checkout.continue_checkout()
    assert "Error: Last Name is required" in checkout.get_error_message()


# TC-CHK-004: Submit empty postal code
def test_submit_empty_postal_code(checkout):
    checkout.fill_info("Jane", "Doe", "")
    checkout.continue_checkout()
    assert "Error: Postal Code is required" in checkout.get_error_message()


# TC-CHK-005: Submit all fields empty
def test_submit_all_fields_empty(checkout):
    checkout.continue_checkout()
    assert "Error: First Name is required" in checkout.get_error_message()


# TC-CHK-006: Enter numeric postal code
def test_enter_numeric_postal_code(checkout):
    checkout.fill_info("Jane", "Doe", "12345")
    assert checkout.get_postal_value() == "12345"
    checkout.continue_checkout()
    checkout.wait_for_overview()


# TC-CHK-007 (ADDED): Cancel returns to cart
def test_cancel_returns_to_cart(driver, checkout):
    checkout.cancel()
    cart = CartPage(driver)
    assert cart.get_title() == "Your Cart"


@pytest.fixture
def overview(driver):
    login = LoginPage(driver)
    login.open()
    login.login(USERNAME, PASSWORD)
    inventory = InventoryPage(driver)
    inventory.wait_until_loaded()
    inventory.add_to_cart("Sauce Labs Backpack")
    inventory.add_to_cart("Sauce Labs Bike Light")
    inventory.open_cart()
    cart = CartPage(driver)
    cart.checkout()
    page = CheckoutPage(driver)
    page.wait_for_page()
    page.fill_info("Jane", "Doe", "12345")
    page.continue_checkout()
    page.wait_for_overview()
    return OverviewPage(driver)


# TC-OVR-001: Verify checkout item list
def test_checkout_item_list(overview):
    assert overview.get_item_names() == ["Sauce Labs Backpack", "Sauce Labs Bike Light"]


# TC-OVR-002: Verify item total
def test_item_total(overview):
    assert overview.get_item_total() == 39.98


# TC-OVR-003: Verify tax calculation
def test_tax_calculation(overview):
    assert overview.get_tax() == 3.20


# TC-OVR-004: Verify final total
def test_final_total(overview):
    assert overview.get_total() == 43.18


# TC-OVR-005: Click Cancel
def test_click_cancel(driver, overview):
    overview.cancel()
    InventoryPage(driver).wait_until_loaded()
    assert "inventory.html" in driver.current_url


# TC-OVR-006: Click Finish
def test_click_finish(driver, overview):
    overview.finish()
    CompletePage(driver).wait_for_page()
    assert "checkout-complete.html" in driver.current_url