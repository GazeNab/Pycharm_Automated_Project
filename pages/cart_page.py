from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class CartPage(BasePage):
    TITLE = (By.CSS_SELECTOR, ".title")
    CART_ITEMS = (By.CSS_SELECTOR, ".cart_item")
    ITEM_NAMES = (By.CSS_SELECTOR, ".inventory_item_name")
    ITEM_PRICES = (By.CSS_SELECTOR, ".inventory_item_price")
    CONTINUE_SHOPPING = (By.ID, "continue-shopping")
    CHECKOUT = (By.ID, "checkout")

    def _remove_xpath(self, name):
        return (
            By.XPATH,
            f"//div[@class='cart_item'][.//div[text()='{name}']]//button",
        )

    def get_item_count(self):
        self.wait.until(EC.visibility_of_element_located(self.TITLE))
        return len(self.driver.find_elements(*self.CART_ITEMS))

    def get_item_names(self):
        self.wait.until(EC.visibility_of_element_located(self.TITLE))
        return [e.text for e in self.driver.find_elements(*self.ITEM_NAMES)]

    def get_item_prices(self):
        self.wait.until(EC.visibility_of_element_located(self.TITLE))
        return [float(e.text.replace("$", "")) for e in self.driver.find_elements(*self.ITEM_PRICES)]

    def remove_item(self, name):
        self.wait.until(EC.element_to_be_clickable(self._remove_xpath(name))).click()

    def continue_shopping(self):
        self.wait.until(EC.element_to_be_clickable(self.CONTINUE_SHOPPING)).click()

    def proceed_to_checkout(self):
        self.wait.until(EC.element_to_be_clickable(self.CHECKOUT)).click()