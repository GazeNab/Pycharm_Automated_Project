from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class OverviewPage(BasePage):
    # Checkout overview
    TITLE = (By.CSS_SELECTOR, ".title")
    CART_ITEMS = (By.CSS_SELECTOR, ".cart_item")
    ITEM_TOTAL = (By.CSS_SELECTOR, ".summary_subtotal_label")
    TAX = (By.CSS_SELECTOR, ".summary_tax_label")
    TOTAL = (By.CSS_SELECTOR, ".summary_total_label")
    CANCEL = (By.ID, "cancel")
    FINISH = (By.ID, "finish")

    # Order complete
    COMPLETE_HEADER = (By.CSS_SELECTOR, ".complete-header")
    BACK_HOME = (By.ID, "back-to-products")
    CART_BADGE = (By.CSS_SELECTOR, ".shopping_cart_badge")

    @staticmethod
    def _parse_amount(text):
        return float(text.split("$")[-1])

    def get_item_count(self):
        self.wait.until(EC.visibility_of_element_located(self.TITLE))
        return len(self.driver.find_elements(*self.CART_ITEMS))

    def get_item_total(self):
        return self._parse_amount(self.wait.until(EC.visibility_of_element_located(self.ITEM_TOTAL)).text)

    def get_tax(self):
        return self._parse_amount(self.wait.until(EC.visibility_of_element_located(self.TAX)).text)

    def get_total(self):
        return self._parse_amount(self.wait.until(EC.visibility_of_element_located(self.TOTAL)).text)

    def click_cancel(self):
        self.wait.until(EC.element_to_be_clickable(self.CANCEL)).click()

    def click_finish(self):
        self.wait.until(EC.element_to_be_clickable(self.FINISH)).click()

    def get_complete_header(self):
        return self.wait.until(EC.visibility_of_element_located(self.COMPLETE_HEADER)).text

    def click_back_home(self):
        self.wait.until(EC.element_to_be_clickable(self.BACK_HOME)).click()

    def is_cart_badge_displayed(self):
        return self.is_visible(self.CART_BADGE)