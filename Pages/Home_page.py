from selenium.webdriver.common.by import By
from Pages.Base_page import BasePage

class HomePage(BasePage):
    SEARCH_INPUT = (By.ID, "quickSearchLookup")
    SEARCH_BUTTON = (By.CSS_SELECTOR, "button.js-quickSearchSubmit")

    def load(self):
        self.driver.get("https://www.apartments.com")
        return self

    def search(self, location):
        self.type(self.SEARCH_INPUT, location)
        self.click(self.SEARCH_BUTTON)