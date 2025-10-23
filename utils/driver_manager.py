"""
WebDriver Manager with enhanced capabilities and error handling
Author: mksudheer090
Date: 2025-10-13 14:01:59 UTC
"""

from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from selenium.webdriver.edge.options import Options as EdgeOptions

from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from selenium.webdriver.edge.service import Service as EdgeService
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager
from webdriver_manager.microsoft import EdgeChromiumDriverManager
from selenium.webdriver.remote.webdriver import WebDriver
from typing import Optional
from Config.settings import settings
from utils.logger import get_logger
import time

logger = get_logger(__name__)


class DriverManager:
    """
    Singleton WebDriver Manager for creating and managing browser instances.
    """

    _instance: Optional['DriverManager'] = None
    _driver: Optional[WebDriver] = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(DriverManager, cls).__new__(cls)
        return cls._instance

    @classmethod
    def get_driver(cls, browser: Optional[str] = None, headless: Optional[bool] = None) -> WebDriver:
        """
        Get or create WebDriver instance.

        Args:
            browser: Browser name (chrome, firefox, edge, safari)
            headless: Run in headless mode

        Returns:
            WebDriver instance
        """
        if cls._driver is not None:
            logger.debug("Returning existing WebDriver instance")
            return cls._driver

        browser = browser or settings.browser
        headless = headless if headless is not None else settings.headless

        logger.info(f"🚀 Initializing WebDriver: {browser.upper()} (headless={headless})")

        try:
            if browser.lower() == "chrome":
                cls._driver = cls._create_chrome_driver(headless)
            elif browser.lower() == "firefox":
                cls._driver = cls._create_firefox_driver(headless)
            elif browser.lower() == "edge":
                cls._driver = cls._create_edge_driver(headless)
            elif browser.lower() == "safari":
                cls._driver = cls._create_safari_driver()
            else:
                raise ValueError(f"Unsupported browser: {browser}")

            # Configure timeouts
            cls._driver.implicitly_wait(settings.implicit_wait)
            cls._driver.set_page_load_timeout(settings.page_load_timeout)
            cls._driver.set_script_timeout(settings.script_timeout)

            # Set window size
            if not headless:
                width, height = settings.get_window_dimensions()
                cls._driver.set_window_size(width, height)

            logger.info(f"✓ WebDriver initialized successfully: {browser.upper()}")
            logger.info(f"  Session ID: {cls._driver.session_id}")

            return cls._driver

        except Exception as e:
            logger.error(f"❌ Failed to initialize WebDriver: {str(e)}")
            raise

    @staticmethod
    def _create_chrome_driver(headless: bool) -> WebDriver:
        """Create Chrome WebDriver with optimized options."""
        options = ChromeOptions()

        # Headless mode
        if headless:
            options.add_argument("--headless=new")

        # Performance optimizations
        options.add_argument("--start-maximized")
        options.add_argument("--disable-notifications")
        options.add_argument("--disable-popup-blocking")
        options.add_argument("--disable-dev-shm-usage")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-gpu")
        options.add_argument("--disable-extensions")
        options.add_argument("--disable-blink-features=AutomationControlled")
        options.add_argument("--disable-infobars")

        # Window size
        width, height = settings.get_window_dimensions()
        options.add_argument(f"--window-size={width},{height}")

        # User agent
        options.add_argument("--user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36")

        # Experimental options
        options.add_experimental_option("excludeSwitches", ["enable-logging", "enable-automation"])
        options.add_experimental_option("useAutomationExtension", False)
        prefs = {
            "profile.default_content_setting_values.notifications": 2,
            "credentials_enable_service": False,
            "profile.password_manager_enabled": False
        }
        options.add_experimental_option("prefs", prefs)

        service = ChromeService(ChromeDriverManager().install())
        return webdriver.Chrome(service=service, options=options)

    @staticmethod
    def _create_firefox_driver(headless: bool) -> WebDriver:
        """Create Firefox WebDriver."""
        options = FirefoxOptions()

        if headless:
            options.add_argument("--headless")

        width, height = settings.get_window_dimensions()
        options.add_argument(f"--width={width}")
        options.add_argument(f"--height={height}")

        service = FirefoxService(GeckoDriverManager().install())
        return webdriver.Firefox(service=service, options=options)

    @staticmethod
    def _create_edge_driver(headless: bool) -> WebDriver:
        """Create Edge WebDriver."""
        options = EdgeOptions()

        if headless:
            options.add_argument("--headless=new")

        options.add_argument("--start-maximized")
        options.add_argument("--disable-notifications")

        service = EdgeService(EdgeChromiumDriverManager().install())
        return webdriver.Edge(service=service, options=options)


    @classmethod
    def quit_driver(cls):
        """Quit WebDriver and clean up."""
        if cls._driver is not None:
            try:
                logger.info("Quitting WebDriver...")
                cls._driver.quit()
                logger.info("✓ WebDriver quit successfully")
            except Exception as e:
                logger.warning(f"⚠ Error quitting WebDriver: {str(e)}")
            finally:
                cls._driver = None

    @classmethod
    def is_driver_alive(cls) -> bool:
        """Check if WebDriver is still alive."""
        if cls._driver is None:
            return False

        try:
            cls._driver.current_url
            return True
        except:
            return False

    @classmethod
    def refresh_driver(cls):
        """Refresh WebDriver instance."""
        cls.quit_driver()
        return cls.get_driver()