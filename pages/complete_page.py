from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class CompletePage(BasePage):
    TITLE = (By.CSS_SELECTOR, ".title")
    HEADER = (By.CSS_SELECTOR, "[data-test='complete-header']")
    TEXT = (By.CSS_SELECTOR, "[data-test='complete-text']")
    BACK_HOME = (By.ID, "back-to-products")

    def wait_for_page(self):
        self.wait.until(EC.url_contains("checkout-complete.html"))

    def get_title(self):
        self.wait.until(EC.text_to_be_present_in_element(self.TITLE, "Checkout: Complete!"))
        return self.driver.find_element(*self.TITLE).text

    def get_header(self):
        return self.wait.until(EC.visibility_of_element_located(self.HEADER)).text

    def get_text(self):
        return self.wait.until(EC.visibility_of_element_located(self.TEXT)).text

    def back_home(self):
        self.wait.until(EC.element_to_be_clickable(self.BACK_HOME)).click()