"""
Screenshot capture utility with Allure integration
Author: mksudheer090
Date: 2025-10-13 14:01:59 UTC
"""

from selenium.webdriver.remote.webdriver import WebDriver
from pathlib import Path
from datetime import datetime
from utils.logger import get_logger
import allure
import base64

logger = get_logger(__name__)


class ScreenshotHelper:
    """Helper class for capturing and managing screenshots."""

    @staticmethod
    def capture_screenshot(
            driver: WebDriver,
            test_name: str,
            description: str = "Screenshot",
            attach_to_allure: bool = True
    ) -> str:
        """
        Capture screenshot and optionally attach to Allure report.

        Args:
            driver: WebDriver instance
            test_name: Name of the test
            description: Screenshot description
            attach_to_allure: Attach to Allure report

        Returns:
            Path to saved screenshot
        """
        try:
            timestamp = datetime.utcnow().strftime("%Y%m%d_%H%M%S_%f")
            sanitized_name = ScreenshotHelper._sanitize_filename(test_name)
            filename = f"{sanitized_name}_{timestamp}.png"

            screenshot_dir = Path("reports/screenshots")
            screenshot_dir.mkdir(parents=True, exist_ok=True)

            filepath = screenshot_dir / filename
            driver.save_screenshot(str(filepath))

            logger.info(f"📸 Screenshot captured: {filepath}")

            # Attach to Allure report
            if attach_to_allure:
                with open(filepath, "rb") as image_file:
                    allure.attach(
                        image_file.read(),
                        name=description,
                        attachment_type=allure.attachment_type.PNG
                    )

            return str(filepath)

        except Exception as e:
            logger.error(f"❌ Failed to capture screenshot: {str(e)}")
            return ""

    @staticmethod
    def capture_full_page_screenshot(driver: WebDriver, test_name: str) -> str:
        """Capture full page screenshot (requires Chrome CDP)."""
        try:
            # Get page dimensions
            total_height = driver.execute_script("return document.body.scrollHeight")
            viewport_height = driver.execute_script("return window.innerHeight")

            logger.info(f"Capturing full page screenshot (height: {total_height}px)")

            # Take screenshot
            timestamp = datetime.utcnow().strftime("%Y%m%d_%H%M%S")
            sanitized_name = ScreenshotHelper._sanitize_filename(test_name)
            filename = f"{sanitized_name}_fullpage_{timestamp}.png"

            screenshot_dir = Path("reports/screenshots")
            filepath = screenshot_dir / filename

            # Use Chrome CDP for full page screenshot
            screenshot_base64 = driver.execute_cdp_cmd(
                "Page.captureScreenshot",
                {"captureBeyondViewport": True}
            )

            with open(filepath, "wb") as f:
                f.write(base64.b64decode(screenshot_base64["data"]))

            logger.info(f"📸 Full page screenshot captured: {filepath}")
            return str(filepath)

        except Exception as e:
            logger.warning(f"⚠ Full page screenshot failed, falling back to regular: {str(e)}")
            return ScreenshotHelper.capture_screenshot(driver, test_name, "Full Page Screenshot")

    @staticmethod
    def capture_on_failure(driver: WebDriver, test_name: str):
        """Capture screenshot on test failure."""
        return ScreenshotHelper.capture_screenshot(
            driver,
            test_name,
            "Failure Screenshot",
            attach_to_allure=True
        )

    @staticmethod
    def _sanitize_filename(name: str) -> str:
        """Sanitize string for use as filename."""
        return "".join(c if c.isalnum() or c in ('-', '_') else '_' for c in name)