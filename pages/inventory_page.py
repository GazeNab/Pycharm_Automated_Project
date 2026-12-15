from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select

from pages.base_page import BasePage


class InventoryPage(BasePage):
    INVENTORY_CONTAINER = (By.ID, "inventory_container")
    INVENTORY_ITEMS = (By.CSS_SELECTOR, ".inventory_item")
    ITEM_NAMES = (By.CSS_SELECTOR, ".inventory_item_name")
    ITEM_PRICES = (By.CSS_SELECTOR, ".inventory_item_price")
    ITEM_DESCRIPTIONS = (By.CSS_SELECTOR, ".inventory_item_desc")
    ITEM_IMAGES = (By.CSS_SELECTOR, "img.inventory_item_img")
    SORT_DROPDOWN = (By.CSS_SELECTOR, ".product_sort_container")
    CART_BADGE = (By.CSS_SELECTOR, ".shopping_cart_badge")
    CART_LINK = (By.CSS_SELECTOR, ".shopping_cart_link")
    BURGER_BUTTON = (By.ID, "react-burger-menu-btn")
    LOGOUT_LINK = (By.ID, "logout_sidebar_link")
    TITLE = (By.CSS_SELECTOR, ".title")
    ADD_TO_CART_BUTTONS = (By.CSS_SELECTOR, ".inventory_item button.btn_inventory")

    def _item_xpath(self, name):
        return (
            By.XPATH,
            f"//div[@class='inventory_item'][.//div[text()='{name}']]//button",
        )

    def wait_until_loaded(self):
        self.wait.until(EC.url_contains("inventory.html"))

    def get_title(self):
        return self.wait.until(EC.visibility_of_element_located(self.TITLE)).text

    def get_product_count(self):
        self.wait.until(EC.visibility_of_element_located(self.INVENTORY_CONTAINER))
        return len(self.driver.find_elements(*self.INVENTORY_ITEMS))

    def get_product_names(self):
        self.wait.until(EC.visibility_of_element_located(self.INVENTORY_CONTAINER))
        return [e.text for e in self.driver.find_elements(*self.ITEM_NAMES)]

    def get_product_prices(self):
        self.wait.until(EC.visibility_of_element_located(self.INVENTORY_CONTAINER))
        return [float(e.text.replace("$", "")) for e in self.driver.find_elements(*self.ITEM_PRICES)]

    def get_product_descriptions(self):
        self.wait.until(EC.visibility_of_element_located(self.INVENTORY_CONTAINER))
        return [e.text for e in self.driver.find_elements(*self.ITEM_DESCRIPTIONS)]

    def get_add_to_cart_buttons(self):
        return self.driver.find_elements(*self.ADD_TO_CART_BUTTONS)

    def add_to_cart(self, name):
        self.wait.until(EC.element_to_be_clickable(self._item_xpath(name))).click()

    def remove_from_cart(self, name):
        slug = name.lower().replace(" ", "-")
        self.wait.until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, f"[data-test='remove-{slug}']"))
        ).click()

    def sort_by(self, value):
        dropdown = self.wait.until(EC.element_to_be_clickable(self.SORT_DROPDOWN))
        Select(dropdown).select_by_value(value)

    def get_sort_selected(self):
        return Select(self.driver.find_element(*self.SORT_DROPDOWN)).first_selected_option.text

    def get_price_labels(self):
        self.wait.until(EC.visibility_of_all_elements_located(self.ITEM_PRICES))
        return [e.text for e in self.driver.find_elements(*self.ITEM_PRICES)]

    def open_product_details(self, name):
        locator = (By.XPATH, f"//div[@class='inventory_item_name' and text()='{name}']")
        self.wait.until(EC.element_to_be_clickable(locator)).click()
        self.wait.until(EC.url_contains("inventory-item.html"))

    def get_cart_badge_count(self):
        if not self.is_visible(self.CART_BADGE):
            return 0
        return int(self.driver.find_element(*self.CART_BADGE).text)

    def get_cart_link_label(self):
        link = self.wait.until(EC.visibility_of_element_located(self.CART_LINK))
        return link.get_attribute("aria-label")

    def open_cart(self):
        self.wait.until(EC.element_to_be_clickable(self.CART_LINK)).click()

    def logout(self):
        self.wait.until(EC.element_to_be_clickable(self.BURGER_BUTTON)).click()
        self.wait.until(EC.element_to_be_clickable(self.LOGOUT_LINK)).click()

    def get_product_images(self):
        self.wait.until(EC.visibility_of_all_elements_located(self.ITEM_IMAGES))
        return self.driver.find_elements(*self.ITEM_IMAGES)