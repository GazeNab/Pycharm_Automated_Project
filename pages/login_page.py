from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class LoginPage(BasePage):
    USERNAME = (By.ID, "user-name")
    PASSWORD = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "login-button")
    ERROR_MESSAGE = (By.CSS_SELECTOR, "[data-test='error']")

    def login(self, username, password):
        self.wait.until(EC.visibility_of_element_located(self.USERNAME)).send_keys(username)
        self.driver.find_element(*self.PASSWORD).send_keys(password)
        self.driver.find_element(*self.LOGIN_BUTTON).click()

    def wait_until_loaded(self):
        self.wait.until(EC.url_contains("inventory.html"))

    def enter_password(self, password):
        self.wait.until(EC.visibility_of_element_located(self.PASSWORD)).send_keys(password)

    def get_password_type(self):
        return self.wait.until(EC.visibility_of_element_located(self.PASSWORD)).get_attribute("type")

    def get_error_message(self):
        return self.wait.until(EC.visibility_of_element_located(self.ERROR_MESSAGE)).text

    def get_username_value(self):
        return self.wait.until(EC.visibility_of_element_located(self.USERNAME)).get_attribute("value")

    def get_password_value(self):
        return self.driver.find_element(*self.PASSWORD).get_attribute("value")
    
    def is_finish_enabled(self):
        return self.wait.until(EC.element_to_be_clickable(self.FINISH)).is_enabled()