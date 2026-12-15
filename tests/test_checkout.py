import pytest
from utilities.flows import reach_checkout_info, reach_overview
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


# TC-CHK-001: If valid ang customer info
def test_submit_valid_customer_information(checkout):
    checkout.fill_info("Jane", "Doe", "12345")
    checkout.continue_checkout()
    checkout.wait_for_overview()


# TC-CHK-002: Sa empty first name
def test_submit_empty_first_name(checkout):
    checkout.fill_info("", "Doe", "12345")
    checkout.continue_checkout()
    assert "Error: First Name is required" in checkout.get_error_message()


# TC-CHK-003: Sa empty last name
def test_submit_empty_last_name(checkout):
    checkout.fill_info("Jane", "", "12345")
    checkout.continue_checkout()
    assert "Error: Last Name is required" in checkout.get_error_message()


# TC-CHK-004: Sa empty postal code
def test_submit_empty_postal_code(checkout):
    checkout.fill_info("Jane", "Doe", "")
    checkout.continue_checkout()
    assert "Error: Postal Code is required" in checkout.get_error_message()


# TC-CHK-005: Sa all fields empty
def test_submit_all_fields_empty(checkout):
    checkout.continue_checkout()
    assert "Error: First Name is required" in checkout.get_error_message()


# TC-CHK-006: If modawat og numeric postal code
def test_enter_numeric_postal_code(checkout):
    checkout.fill_info("Jane", "Doe", "12345")
    assert checkout.get_postal_value() == "12345"
    checkout.continue_checkout()
    checkout.wait_for_overview()


# TC-CHK-007: If mo return sa cart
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


# TC-OVR-001: M verify sa checkout item list
def test_checkout_item_list(overview):
    assert overview.get_item_names() == ["Sauce Labs Backpack", "Sauce Labs Bike Light"]


# TC-OVR-002: Mo verify sa item total
def test_item_total(overview):
    assert overview.get_item_total() == 39.98


# TC-OVR-003: Mo verify sa tax calculation
def test_tax_calculation(overview):
    assert overview.get_tax() == 3.20


# TC-OVR-004: Mo verify sa final total
def test_final_total(overview):
    assert overview.get_total() == 43.18


# TC-OVR-005: If mo work ang click Cancel
def test_click_cancel(driver, overview):
    overview.cancel()
    InventoryPage(driver).wait_until_loaded()
    assert "inventory.html" in driver.current_url


# TC-OVR-006: If mo work ang click Finish
def test_click_finish(driver, overview):
    overview.finish()
    CompletePage(driver).wait_for_page()
    assert "checkout-complete.html" in driver.current_url

# TC-OVR-007: If ang total equals subtotal plus tax
def test_total_equals_subtotal_plus_tax(overview):
    assert round(overview.get_item_total() + overview.get_tax(), 2) == overview.get_total()

# TC-CHK-008: Sa error user
def test_continue_button_enabled(driver):
    checkout = reach_checkout_info(driver, "error_user")
    assert checkout.is_continue_enabled()


# TC-OVR-008: Sa problem user
def test_finish_button_enabled(driver):
    overview = reach_overview(driver, "problem_user")
    assert overview.is_finish_enabled()

