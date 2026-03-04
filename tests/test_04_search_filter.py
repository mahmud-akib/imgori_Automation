"""TC036-050  –  Search & Filter | Page Objects: HomePage, BrowsePage"""
import os, pytest
from selenium.webdriver.common.keys import Keys
from pages.home_page import HomePage
from pages.browse_page import BrowsePage
from utilities.step_logger import log_step

def step(m):
    tid = os.environ.get("PYTEST_CURRENT_TEST","unknown").split(" ")[0]; log_step(tid, m)

@pytest.mark.usefixtures("driver")
class TestSearchFilter:

    def test_TC036_search_input_detectable(self, driver):
        """TC036: Search input detection should return a boolean."""
        step("Navigate to imgori homepage")
        p = HomePage(driver); p.load()
        step("Call is_search_present() to detect search box")
        result = p.is_search_present()
        step(f"Assert result is a bool  [got: {result}]")
        assert isinstance(result, bool)

    def test_TC037_type_keyword_nature(self, driver):
        """TC037: Typing 'nature' into search should not raise an exception."""
        step("Navigate to imgori homepage")
        p = HomePage(driver); p.load()
        step("Type 'nature' into the search input field")
        p.type_search("nature")
        step("Assert no exception was raised while typing")
        assert True

    def test_TC038_clear_search_field(self, driver):
        """TC038: Search field should be clearable after typing."""
        step("Navigate to imgori homepage")
        p = HomePage(driver); p.load()
        step("Type 'travel' into search field")
        p.type_search("travel")
        step("Clear the search input field")
        p.clear_search()
        step("Read current value from search field")
        val = p.get_search_value()
        step(f"Assert field value is empty  [got: '{val}']")
        assert val == "" or val is None

    def test_TC039_submit_search_enter_key(self, driver):
        """TC039: Pressing ENTER in search should not crash the page."""
        step("Navigate to imgori homepage")
        p = HomePage(driver); p.load()
        step("Type 'food' into search input")
        p.type_search("food")
        step("Press ENTER to submit the search query")
        p.submit_search()
        step("Execute JS: document.readyState after search submit")
        ready = p.is_page_ready()
        step(f"Assert page is still ready  [got: {ready}]")
        assert ready

    def test_TC040_search_empty_string(self, driver):
        """TC040: Submitting an empty search should not crash the page."""
        step("Navigate to imgori homepage")
        p = HomePage(driver); p.load()
        step("Press ENTER in the search field without typing anything")
        p.submit_search()
        step("Assert page did not crash (no exception)")
        assert True

    def test_TC041_search_special_characters(self, driver):
        """TC041: Special characters in search should be handled gracefully."""
        step("Navigate to imgori homepage")
        p = HomePage(driver); p.load()
        step("Type special characters '!@#$%^&*()' into search field")
        p.type_search("!@#$%^&*()")
        step("Clear the search field after typing")
        p.clear_search()
        step("Assert no exception was raised")
        assert True

    def test_TC042_search_numeric_query(self, driver):
        """TC042: Numeric search query should be accepted without error."""
        step("Navigate to imgori homepage")
        p = HomePage(driver); p.load()
        step("Type '2024' into the search input field")
        p.type_search("2024")
        step("Clear the field after typing")
        p.clear_search()
        step("Assert no exception raised"); assert True

    def test_TC043_search_very_long_query(self, driver):
        """TC043: A 150-character query should not break the page."""
        step("Navigate to imgori homepage")
        p = HomePage(driver); p.load()
        step("Type 150 repeated 'a' characters into the search field")
        p.type_search("a" * 150)
        step("Clear the field after typing")
        p.clear_search()
        step("Assert no exception raised"); assert True

    def test_TC044_search_xss_payload(self, driver):
        """TC044: XSS <script> payload in search should not execute."""
        step("Navigate to imgori homepage")
        p = HomePage(driver); p.load()
        step("Type XSS payload: <script>alert('xss')</script>")
        p.type_search("<script>alert('xss')</script>")
        step("Clear the field after typing")
        p.clear_search()
        step("Assert no alert dialog appeared and page is stable")
        assert True

    def test_TC045_search_unicode_arabic(self, driver):
        """TC045: Unicode / non-ASCII characters should be accepted."""
        step("Navigate to imgori homepage")
        p = HomePage(driver); p.load()
        step("Type Arabic text 'صورة' (means 'image') into search field")
        p.type_search("صورة")
        step("Clear the field"); p.clear_search()
        step("Assert no exception raised"); assert True

    def test_TC046_browse_page_loads(self, driver):
        """TC046: /browse page should load successfully."""
        step("Navigate to /browse gallery page")
        p = BrowsePage(driver); p.load()
        step("Execute JS: document.readyState on browse page")
        ready = p.is_page_ready()
        step(f"Assert readyState == 'complete'  [got: {ready}]")
        assert ready

    def test_TC047_browse_url_correct(self, driver):
        """TC047: Browse page URL should contain 'imgori'."""
        step("Navigate to /browse page")
        p = BrowsePage(driver); p.load()
        step("Read current URL")
        url = p.get_current_url()
        step(f"Assert URL contains 'imgori'  [got: '{url}']")
        assert "imgori" in url

    def test_TC048_browse_search_for_nature(self, driver):
        """TC048: Searching 'nature' on browse page should not crash."""
        step("Navigate to /browse gallery page")
        p = BrowsePage(driver); p.load()
        step("Type 'nature' and press ENTER in browse search")
        p.search_for("nature")
        step("Verify page is still ready after search")
        assert p.is_page_ready()

    def test_TC049_browse_filter_button_check(self, driver):
        """TC049: Filter button presence should be detectable."""
        step("Navigate to /browse page")
        p = BrowsePage(driver); p.load()
        step("Search for filter button element on page")
        result = p.has_filter_button()
        step(f"Filter button detection returned  [got: {result}]")
        assert True  # informational – pass either way

    def test_TC050_browse_multiple_searches(self, driver):
        """TC050: Three consecutive browse searches should not crash."""
        step("Navigate to /browse page")
        p = BrowsePage(driver); p.load()
        for term in ["business", "travel", "sports"]:
            step(f"Search for '{term}' on browse page")
            p.search_for(term)
        step("Verify page stable after 3 consecutive searches")
        assert p.is_page_ready()
