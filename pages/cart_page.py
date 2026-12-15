from selenium.common.exceptions import ElementClickInterceptedException, StaleElementReferenceException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class CartPage(BasePage):
    TITLE = (By.CSS_SELECTOR, ".title")
    CART_LIST = (By.CSS_SELECTOR, ".cart_list")
    CART_ITEMS = (By.CSS_SELECTOR, ".cart_item")
    CART_QUANTITY = (By.CSS_SELECTOR, ".cart_quantity")
    ITEM_NAMES = (By.CSS_SELECTOR, ".cart_item .inventory_item_name")
    ITEM_PRICES = (By.CSS_SELECTOR, ".cart_item .inventory_item_price")
    CONTINUE_SHOPPING = (By.ID, "continue-shopping")
    CHECKOUT = (By.ID, "checkout")

    def get_title(self):
        self.wait.until(EC.text_to_be_present_in_element(self.TITLE, "Your Cart"))
        return self.driver.find_element(*self.TITLE).text

    def get_item_names(self):
        self.wait.until(EC.visibility_of_element_located(self.CART_LIST))
        return [e.text for e in self.driver.find_elements(*self.ITEM_NAMES)]

    def get_item_prices(self):
        self.wait.until(EC.visibility_of_element_located(self.CART_LIST))
        return [float(e.text.replace("$", "")) for e in self.driver.find_elements(*self.ITEM_PRICES)]

    def get_item_count(self):
        self.wait.until(EC.visibility_of_element_located(self.CART_LIST))
        return len(self.driver.find_elements(*self.CART_ITEMS))

    def remove_item(self, name):
        slug = name.lower().replace(" ", "-")
        locator = (By.CSS_SELECTOR, f"[data-test='remove-{slug}']")

        def click_until_removed(driver):
            buttons = driver.find_elements(*locator)
            if not buttons:
                return True
            try:
                buttons[0].click()
            except (StaleElementReferenceException, ElementClickInterceptedException):
                pass
            return False

        self.wait.until(click_until_removed)

    def continue_shopping(self):
        self.wait.until(EC.element_to_be_clickable(self.CONTINUE_SHOPPING)).click()

    def checkout(self):
        self.wait.until(EC.element_to_be_clickable(self.CHECKOUT)).click()

    def wait_for_checkout_page(self):
        self.wait.until(EC.url_contains("checkout-step-one.html"))

    def get_quantities(self):
        self.wait.until(EC.visibility_of_all_elements_located(self.CART_QUANTITY))
        return [e.text for e in self.driver.find_elements(*self.CART_QUANTITY)]