import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.overview_page import OverviewPage
from pages.complete_page import CompletePage
from config.config import USERNAME, PASSWORD


@pytest.fixture
def complete(driver):
    login = LoginPage(driver)
    login.open()
    login.login(USERNAME, PASSWORD)
    inventory = InventoryPage(driver)
    inventory.wait_until_loaded()
    inventory.add_to_cart("Sauce Labs Backpack")
    inventory.open_cart()
    cart = CartPage(driver)
    cart.checkout()
    checkout = CheckoutPage(driver)
    checkout.wait_for_page()
    checkout.fill_info("Jane", "Doe", "12345")
    checkout.continue_checkout()
    checkout.wait_for_overview()
    OverviewPage(driver).finish()
    page = CompletePage(driver)
    page.wait_for_page()
    return page


# TC-ORD-001: If successful ang transaction
def test_successful_transaction(complete):
    assert complete.get_header() == "Thank you for your order!"


# TC-ORD-002: If sakto ang success ang message
def test_success_message(complete):
    assert complete.get_text() == (
        "Your order has been dispatched, and will arrive just as fast as the pony can get there!"
    )


# TC-ORD-003: If maka click back home
def test_click_back_home(driver, complete):
    complete.back_home()
    InventoryPage(driver).wait_until_loaded()
    assert "inventory.html" in driver.current_url


# TC-ORD-006: If naa bay complete title
def test_completion_page_title(complete):
    assert complete.get_title() == "Checkout: Complete!"


# TC-ORD-007 (ADDED): If empty ang cart afer a complete order
def test_cart_empty_after_order(driver, complete):
    complete.back_home()
    inventory = InventoryPage(driver)
    inventory.wait_until_loaded()
    assert inventory.get_cart_link_label() == "Cart, empty"