import allure
from Pages.Home_page import HomePage

@allure.feature("Homepage")
@allure.severity(allure.severity_level.CRITICAL)
def test_homepage_loads(driver):
    page = HomePage(driver)
    page.load()
    assert "apartments" in driver.title.lower()