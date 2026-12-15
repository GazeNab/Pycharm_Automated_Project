from utilities.helpers import parse_price
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class OverviewPage(BasePage):
    ITEM_NAMES = (By.CSS_SELECTOR, ".cart_item .inventory_item_name")
    SUBTOTAL = (By.CSS_SELECTOR, "[data-test='subtotal-label']")
    TAX = (By.CSS_SELECTOR, "[data-test='tax-label']")
    TOTAL = (By.CSS_SELECTOR, "[data-test='total-label']")
    CANCEL = (By.ID, "cancel")
    FINISH = (By.ID, "finish")

    def get_item_names(self):
        self.wait.until(EC.visibility_of_element_located(self.ITEM_NAMES))
        return [e.text for e in self.driver.find_elements(*self.ITEM_NAMES)]

    def _get_amount(self, locator):
        text = self.wait.until(EC.visibility_of_element_located(locator)).text
        return parse_price(text)

    def get_item_total(self):
        return self._get_amount(self.SUBTOTAL)

    def get_tax(self):
        return self._get_amount(self.TAX)

    def get_total(self):
        return self._get_amount(self.TOTAL)

    def cancel(self):
        self.wait.until(EC.element_to_be_clickable(self.CANCEL)).click()

    def finish(self):
        self.wait.until(EC.element_to_be_clickable(self.FINISH)).click()