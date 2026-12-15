from config.config import PASSWORD
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.overview_page import OverviewPage


def login_as(driver, username):
    login = LoginPage(driver)
    login.open()
    login.login(username, PASSWORD)
    inventory = InventoryPage(driver)
    inventory.wait_until_loaded()
    return inventory


def reach_checkout_info(driver, username):
    inventory = login_as(driver, username)
    inventory.add_to_cart("Sauce Labs Backpack")
    inventory.open_cart()
    CartPage(driver).checkout()
    page = CheckoutPage(driver)
    page.wait_for_page()
    return page


def reach_overview(driver, username):
    inventory = login_as(driver, username)
    inventory.add_to_cart("Sauce Labs Backpack")
    inventory.add_to_cart("Sauce Labs Bike Light")
    inventory.open_cart()
    CartPage(driver).checkout()
    page = CheckoutPage(driver)
    page.wait_for_page()
    page.fill_info("Jane", "Doe", "12345")
    page.continue_checkout()
    page.wait_for_overview()
    return OverviewPage(driver)