from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select

from pages.base_page import BasePage


class InventoryPage(BasePage):
    INVENTORY_CONTAINER = (By.ID, "inventory_container")       # ID
    INVENTORY_ITEMS = (By.CSS_SELECTOR, ".inventory_item")     # CSS
    ITEM_NAMES = (By.CSS_SELECTOR, ".inventory_item_name")
    ITEM_PRICES = (By.CSS_SELECTOR, ".inventory_item_price")
    SORT_DROPDOWN = (By.CSS_SELECTOR, ".product_sort_container")
    CART_BADGE = (By.CSS_SELECTOR, ".shopping_cart_badge")
    CART_LINK = (By.CSS_SELECTOR, ".shopping_cart_link")

    def _item_xpath(self, name):
        return (
            By.XPATH,
            f"//div[@class='inventory_item'][.//div[text()='{name}']]//button",
        )  # XPath

    def get_product_count(self):
        self.wait.until(EC.visibility_of_element_located(self.INVENTORY_CONTAINER))
        return len(self.driver.find_elements(*self.INVENTORY_ITEMS))

    def get_product_names(self):
        self.wait.until(EC.visibility_of_element_located(self.INVENTORY_CONTAINER))
        return [e.text for e in self.driver.find_elements(*self.ITEM_NAMES)]

    def get_product_prices(self):
        self.wait.until(EC.visibility_of_element_located(self.INVENTORY_CONTAINER))
        return [float(e.text.replace("$", "")) for e in self.driver.find_elements(*self.ITEM_PRICES)]

    def add_to_cart(self, name):
        self.wait.until(EC.element_to_be_clickable(self._item_xpath(name))).click()

    def sort_by(self, value):
        dropdown = self.wait.until(EC.element_to_be_clickable(self.SORT_DROPDOWN))
        Select(dropdown).select_by_value(value)

    def get_cart_badge_count(self):
        if not self.is_visible(self.CART_BADGE):
            return 0
        return int(self.driver.find_element(*self.CART_BADGE).text)

    def open_cart(self):
        self.wait.until(EC.element_to_be_clickable(self.CART_LINK)).click()