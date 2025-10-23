import pytest
from utils.driver_factory import get_driver
from Config.settings import settings

@pytest.fixture(scope="function")
def driver(request):
    driver = get_driver()
    yield driver
    if request.node.rep_call.failed:
        driver.save_screenshot(f"reports/screenshots/{request.node.name}.png")
    driver.quit()

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    setattr(item, "rep_" + rep.when, rep)