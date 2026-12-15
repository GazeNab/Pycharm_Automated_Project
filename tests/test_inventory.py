import pytest
from utilities.flows import login_as
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from config.config import USERNAME, PASSWORD

ALL_NAMES = [
    "Sauce Labs Backpack", "Sauce Labs Bike Light", "Sauce Labs Bolt T-Shirt",
    "Sauce Labs Fleece Jacket", "Sauce Labs Onesie", "Test.allTheThings() T-Shirt (Red)",
]
ALL_PRICES = [29.99, 9.99, 15.99, 49.99, 7.99, 15.99]


@pytest.fixture
def inventory(driver):
    login = LoginPage(driver)
    login.open()
    login.login(USERNAME, PASSWORD)
    page = InventoryPage(driver)
    page.wait_until_loaded()
    return page


# TC-PROD-001: Mo verify sa invetory page
def test_inventory_page_loading(inventory):
    assert inventory.get_title() == "Products"


# TC-PROD-002: Sa product count
def test_product_count(inventory):
    assert inventory.get_product_count() == 6


# TC-PROD-003: Sa product names
def test_product_names(inventory):
    assert sorted(inventory.get_product_names()) == sorted(ALL_NAMES)


# TC-PROD-004: Sa product prices
def test_product_prices(inventory):
    assert sorted(inventory.get_product_prices()) == sorted(ALL_PRICES)


# TC-PROD-005: Sa add one product to cart
def test_add_one_product_to_cart(inventory):
    inventory.add_to_cart("Sauce Labs Backpack")
    assert inventory.get_cart_badge_count() == 1


# TC-PROD-006: If maka add muliple products
def test_add_multiple_products_to_cart(inventory):
    for name in ["Sauce Labs Backpack", "Sauce Labs Bike Light", "Sauce Labs Bolt T-Shirt"]:
        inventory.add_to_cart(name)
    assert inventory.get_cart_badge_count() == 3


# TC-PROD-007: Mo remove product sa inventory
def test_remove_product_from_inventory(inventory):
    inventory.add_to_cart("Sauce Labs Backpack")
    inventory.add_to_cart("Sauce Labs Bike Light")
    inventory.remove_from_cart("Sauce Labs Backpack")
    assert inventory.get_cart_badge_count() == 1


# TC-PROD-008: Mo sort products A to Z
def test_sort_name_a_to_z(inventory):
    inventory.sort_by("az")
    names = inventory.get_product_names()
    assert names == sorted(names)


# TC-PROD-009: Mo sort products Z to A
def test_sort_name_z_to_a(inventory):
    inventory.sort_by("za")
    names = inventory.get_product_names()
    assert names == sorted(names, reverse=True)


# TC-PROD-010: Mort products by price low to high
def test_sort_price_low_to_high(inventory):
    inventory.sort_by("lohi")
    prices = inventory.get_product_prices()
    assert prices == sorted(prices)


# TC-PROD-011: Mort products by price high to low
def test_sort_price_high_to_low(inventory):
    inventory.sort_by("hilo")
    prices = inventory.get_product_prices()
    assert prices == sorted(prices, reverse=True)


# TC-PROD-012: If tanan product naay "add to cart" button
def test_every_product_has_add_to_cart_button(inventory):
    buttons = inventory.get_add_to_cart_buttons()
    assert len(buttons) == 6
    for button in buttons:
        assert button.text == "Add to cart"
        assert button.is_enabled()


# TC-PROD-013: If empty cart mo hide sa badge and labels the cart icon
def test_empty_cart_icon_state(inventory):
    assert inventory.get_cart_link_label() == "Cart, empty"
    assert inventory.is_visible(InventoryPage.CART_BADGE) is False


# TC-PROD-014: If tanan product kay naay description
def test_every_product_has_description(inventory):
    descriptions = inventory.get_product_descriptions()
    assert len(descriptions) == 6
    for description in descriptions:
        assert description.strip() != ""

# TC-PROD-015): If every product kay naay image
def test_every_product_has_image(inventory):
    images = inventory.get_product_images()
    assert len(images) == 6
    for image in images:
        assert image.get_attribute("src") != ""

# TC-PROD-016: If mo sort dropdown to Name (A to Z)
def test_sort_default_is_name_a_to_z(driver):
    inventory = login_as(driver, "visual_user")
    assert inventory.get_sort_selected() == "Name (A to Z)"


# TC-PROD-017: If tanan product price starts with a dollar sign
def test_prices_start_with_dollar_sign(driver):
    inventory = login_as(driver, "error_user")
    for label in inventory.get_price_labels():
        assert label.startswith("$")


# TC-PROD-018: If mo click ka og product name mo open sa details page
def test_product_name_opens_details(driver):
    inventory = login_as(driver, "problem_user")
    inventory.open_product_details("Sauce Labs Backpack")
    assert "inventory-item.html" in driver.current_url