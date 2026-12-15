from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class CheckoutPage(BasePage):
    TITLE = (By.CSS_SELECTOR, ".title")
    FIRST_NAME = (By.NAME, "firstName")
    LAST_NAME = (By.NAME, "lastName")
    POSTAL_CODE = (By.NAME, "postalCode")
    CONTINUE = (By.ID, "continue")
    CANCEL = (By.ID, "cancel")
    ERROR = (By.CSS_SELECTOR, "[data-test='error']")

    def wait_for_page(self):
        self.wait.until(EC.url_contains("checkout-step-one.html"))

    def fill_info(self, first, last, postal):
        for locator, value in (
            (self.FIRST_NAME, first),
            (self.LAST_NAME, last),
            (self.POSTAL_CODE, postal),
        ):
            field = self.wait.until(EC.visibility_of_element_located(locator))
            field.clear()
            field.send_keys(value)

    def continue_checkout(self):
        self.wait.until(EC.element_to_be_clickable(self.CONTINUE)).click()

    def cancel(self):
        self.wait.until(EC.element_to_be_clickable(self.CANCEL)).click()

    def get_error_message(self):
        return self.wait.until(EC.visibility_of_element_located(self.ERROR)).text

    def get_postal_value(self):
        field = self.wait.until(EC.visibility_of_element_located(self.POSTAL_CODE))
        return field.get_attribute("value")

    def wait_for_overview(self):
        self.wait.until(EC.text_to_be_present_in_element(self.TITLE, "Checkout: Overview"))

    def is_continue_enabled(self):
        return self.wait.until(EC.element_to_be_clickable((By.ID, "continue"))).is_enabled()