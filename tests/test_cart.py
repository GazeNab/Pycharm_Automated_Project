import pytest
from utilities.flows import login_as
from pages.cart_page import CartPage
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from config.config import USERNAME, PASSWORD


@pytest.fixture
def inventory(driver):
    login = LoginPage(driver)
    login.open()
    login.login(USERNAME, PASSWORD)
    page = InventoryPage(driver)
    page.wait_until_loaded()
    return page


# TC-CART-001: Mo open shopping cart
def test_open_shopping_cart(driver, inventory):
    inventory.add_to_cart("Sauce Labs Backpack")
    inventory.open_cart()
    cart = CartPage(driver)
    assert cart.get_title() == "Your Cart"


# TC-CART-002: Mo verify sa product
def test_verify_selected_product(driver, inventory):
    inventory.add_to_cart("Sauce Labs Backpack")
    inventory.open_cart()
    cart = CartPage(driver)
    assert cart.get_item_names() == ["Sauce Labs Backpack"]


# TC-CART-003: Mo verify sa product price
def test_verify_product_price(driver, inventory):
    inventory.add_to_cart("Sauce Labs Backpack")
    inventory.open_cart()
    cart = CartPage(driver)
    assert cart.get_item_prices() == [29.99]


# TC-CART-004: Mo remove og product sa cart
def test_remove_product_from_cart(driver, inventory):
    inventory.add_to_cart("Sauce Labs Backpack")
    inventory.add_to_cart("Sauce Labs Bike Light")
    inventory.open_cart()
    cart = CartPage(driver)
    cart.remove_item("Sauce Labs Backpack")
    assert cart.get_item_names() == ["Sauce Labs Bike Light"]


# TC-CART-005: Mo remove all products
def test_remove_all_products(driver, inventory):
    inventory.add_to_cart("Sauce Labs Backpack")
    inventory.add_to_cart("Sauce Labs Bike Light")
    inventory.open_cart()
    cart = CartPage(driver)
    cart.remove_item("Sauce Labs Backpack")
    cart.remove_item("Sauce Labs Bike Light")
    assert cart.get_item_count() == 0


# TC-CART-006: Mo test sa continue shopping
def test_continue_shopping(driver, inventory):
    inventory.add_to_cart("Sauce Labs Backpack")
    inventory.open_cart()
    cart = CartPage(driver)
    cart.continue_shopping()
    InventoryPage(driver).wait_until_loaded()
    assert "inventory.html" in driver.current_url


# TC-CART-007: Mo test sa proceed sa checkout
def test_proceed_to_checkout(driver, inventory):
    inventory.add_to_cart("Sauce Labs Backpack")
    inventory.open_cart()
    cart = CartPage(driver)
    cart.checkout()
    cart.wait_for_checkout_page()
    assert "checkout-step-one.html" in driver.current_url


# TC-CART-008: Mo test sa cart item if same sa addded products
def test_cart_item_count_matches_added(driver, inventory):
    for name in ["Sauce Labs Backpack", "Sauce Labs Bike Light", "Sauce Labs Bolt T-Shirt"]:
        inventory.add_to_cart(name)
    inventory.open_cart()
    cart = CartPage(driver)
    assert cart.get_item_count() == 3

# TC-CART-009: If kada usa ka product sa cart has quantity 1
def test_cart_item_quantity_is_one(driver):
    inventory = login_as(driver, "visual_user")
    inventory.add_to_cart("Sauce Labs Backpack")
    inventory.open_cart()
    assert CartPage(driver).get_quantities() == ["1"]