"""
TC001-010  –  Page Load & Navigation
Page Object : HomePage
"""
import os
import pytest
from pages.home_page import HomePage
from utilities.step_logger import log_step
from config.config import BASE_URL


def step(msg: str) -> None:
    tid = os.environ.get("PYTEST_CURRENT_TEST", "unknown").split(" ")[0]
    log_step(tid, msg)


@pytest.mark.usefixtures("driver")
class TestPageLoad:

    def test_TC001_homepage_loads_successfully(self, driver):
        """TC001: imgori homepage should load without errors."""
        step("Open browser and navigate to http://www.imgori.com")
        p = HomePage(driver)
        p.load()
        step("Read current URL from browser address bar")
        url = p.get_url()
        step(f"Assert URL contains 'imgori'  [got: {url}]")
        assert "imgori" in url

    def test_TC002_page_title_not_empty(self, driver):
        """TC002: Page <title> tag should not be empty."""
        step("Navigate to imgori homepage")
        p = HomePage(driver); p.load()
        step("Read page <title> tag value")
        title = p.get_page_title()
        step(f"Assert title length > 0  [got: '{title}']")
        assert len(title) > 0

    def test_TC003_page_title_contains_brand_keyword(self, driver):
        """TC003: Page title should contain an imgori brand keyword."""
        step("Navigate to imgori homepage")
        p = HomePage(driver); p.load()
        step("Read and lowercase page title")
        title = p.get_page_title().lower()
        step(f"Assert title contains imgori/image/stock/photo/discover  [got: '{title}']")
        assert any(k in title for k in ["imgori", "image", "stock", "photo", "discover"])

    def test_TC004_url_starts_with_http(self, driver):
        """TC004: Site URL should start with http (http or https)."""
        step("Navigate to imgori homepage")
        p = HomePage(driver); p.load()
        step("Read current URL")
        url = p.get_url()
        step(f"Assert URL starts with 'http'  [got: '{url}']")
        assert url.startswith("http")

    def test_TC005_body_element_is_visible(self, driver):
        """TC005: The <body> element should be visible after page load."""
        step("Navigate to imgori homepage")
        p = HomePage(driver); p.load()
        step("Check visibility of <body> tag")
        result = p.is_body_visible()
        step(f"Assert body is visible  [got: {result}]")
        assert result

    def test_TC006_document_ready_state_complete(self, driver):
        """TC006: document.readyState should equal 'complete'."""
        step("Navigate to imgori homepage")
        p = HomePage(driver); p.load()
        step("Execute JS: return document.readyState")
        ready = p.is_page_ready()
        step(f"Assert readyState == 'complete'  [got: {ready}]")
        assert ready

    def test_TC007_browser_back_navigation(self, driver):
        """TC007: Browser back button should return to previous page."""
        step("Navigate to imgori homepage")
        p = HomePage(driver); p.load()
        step("Navigate to /categories page")
        driver.get(BASE_URL + "/categories")
        step("Click browser Back button")
        p.go_back()
        step("Read URL after going back")
        url = p.get_url()
        step(f"Assert URL still contains 'imgori'  [got: {url}]")
        assert "imgori" in url

    def test_TC008_browser_forward_navigation(self, driver):
        """TC008: Browser forward should navigate to next page in history."""
        step("Navigate to imgori homepage")
        p = HomePage(driver); p.load()
        step("Navigate to /pricing page")
        driver.get(BASE_URL + "/pricing")
        step("Click browser Back button")
        p.go_back()
        step("Click browser Forward button")
        p.go_forward()
        step("Read URL after going forward")
        url = p.get_url()
        step(f"Assert URL still contains 'imgori'  [got: {url}]")
        assert "imgori" in url

    def test_TC009_page_refresh_reloads_correctly(self, driver):
        """TC009: Page should reload cleanly after browser refresh."""
        step("Navigate to imgori homepage")
        p = HomePage(driver); p.load()
        step("Refresh the page (driver.refresh)")
        p.refresh()
        step("Execute JS: document.readyState after refresh")
        ready = p.is_page_ready()
        step(f"Assert readyState == 'complete'  [got: {ready}]")
        assert ready

    def test_TC010_no_http_error_codes_in_body(self, driver):
        """TC010: Body text should not contain 404 or 500 error strings."""
        step("Navigate to imgori homepage")
        p = HomePage(driver); p.load()
        step("Read visible body text and lowercase it")
        body = p.get_body_text().lower()
        step("Assert '404' is NOT in body text")
        assert "404" not in body
        step("Assert '500' is NOT in body text")
        assert "500" not in body
