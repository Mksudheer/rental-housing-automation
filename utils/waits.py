"""
Enhanced wait utilities for Selenium
Author: mksudheer090
Date: 2025-10-13 14:01:59 UTC
"""

from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from typing import Tuple, Callable, Any
from Config.settings import settings
from utils.logger import get_logger

logger = get_logger(__name__)


class WaitHelper:
    """Enhanced wait helper with custom conditions."""

    @staticmethod
    def wait_for_element_visible(
            driver: WebDriver,
            locator: Tuple[str, str],
            timeout: int = None,
            poll_frequency: float = 0.5
    ) -> WebElement:
        """
        Wait for element to be visible.

        Args:
            driver: WebDriver instance
            locator: Tuple of (By, value)
            timeout: Maximum wait time in seconds
            poll_frequency: Polling interval

        Returns:
            WebElement when visible
        """
        timeout = timeout or settings.explicit_wait
        try:
            logger.debug(f"Waiting for element to be visible: {locator}")
            return WebDriverWait(driver, timeout, poll_frequency).until(
                EC.visibility_of_element_located(locator)
            )
        except TimeoutException:
            logger.error(f"❌ Timeout waiting for element: {locator}")
            raise

    @staticmethod
    def wait_for_element_clickable(
            driver: WebDriver,
            locator: Tuple[str, str],
            timeout: int = None
    ) -> WebElement:
        """Wait for element to be clickable."""
        timeout = timeout or settings.explicit_wait
        try:
            logger.debug(f"Waiting for element to be clickable: {locator}")
            return WebDriverWait(driver, timeout).until(
                EC.element_to_be_clickable(locator)
            )
        except TimeoutException:
            logger.error(f"❌ Timeout waiting for clickable element: {locator}")
            raise

    @staticmethod
    def wait_for_element_present(
            driver: WebDriver,
            locator: Tuple[str, str],
            timeout: int = None
    ) -> WebElement:
        """Wait for element to be present in DOM."""
        timeout = timeout or settings.explicit_wait
        return WebDriverWait(driver, timeout).until(
            EC.presence_of_element_located(locator)
        )

    @staticmethod
    def wait_for_elements_visible(
            driver: WebDriver,
            locator: Tuple[str, str],
            timeout: int = None
    ) -> list:
        """Wait for all elements matching locator to be visible."""
        timeout = timeout or settings.explicit_wait
        return WebDriverWait(driver, timeout).until(
            EC.visibility_of_all_elements_located(locator)
        )

    @staticmethod
    def wait_for_element_invisible(
            driver: WebDriver,
            locator: Tuple[str, str],
            timeout: int = None
    ) -> bool:
        """Wait for element to become invisible."""
        timeout = timeout or settings.explicit_wait
        return WebDriverWait(driver, timeout).until(
            EC.invisibility_of_element_located(locator)
        )

    @staticmethod
    def wait_for_text_present(
            driver: WebDriver,
            locator: Tuple[str, str],
            text: str,
            timeout: int = None
    ) -> bool:
        """Wait for specific text to be present in element."""
        timeout = timeout or settings.explicit_wait
        return WebDriverWait(driver, timeout).until(
            EC.text_to_be_present_in_element(locator, text)
        )

    @staticmethod
    def wait_for_url_contains(
            driver: WebDriver,
            url_fragment: str,
            timeout: int = None
    ) -> bool:
        """Wait for URL to contain specific fragment."""
        timeout = timeout or settings.explicit_wait
        return WebDriverWait(driver, timeout).until(
            EC.url_contains(url_fragment)
        )

    @staticmethod
    def wait_for_page_load(driver: WebDriver, timeout: int = None):
        """Wait for page to be fully loaded."""
        timeout = timeout or settings.page_load_timeout
        WebDriverWait(driver, timeout).until(
            lambda d: d.execute_script("return document.readyState") == "complete"
        )
        logger.debug("✓ Page loaded completely")

    @staticmethod
    def wait_for_ajax(driver: WebDriver, timeout: int = None):
        """Wait for jQuery AJAX calls to complete."""
        timeout = timeout or settings.explicit_wait
        WebDriverWait(driver, timeout).until(
            lambda d: d.execute_script("return jQuery.active == 0")
        )
        logger.debug("✓ AJAX calls completed")

    @staticmethod
    def wait_for_custom_condition(
            driver: WebDriver,
            condition: Callable[[WebDriver], Any],
            timeout: int = None,
            message: str = "Custom condition not met"
    ):
        """Wait for custom condition to be met."""
        timeout = timeout or settings.explicit_wait
        try:
            return WebDriverWait(driver, timeout).until(condition)
        except TimeoutException:
            logger.error(f"❌ {message}")
            raise