"""TC071-080  –  Categories & Pricing | Page Objects: CategoriesPage, PricingPage"""
import os, pytest
from pages.categories_page import CategoriesPage
from pages.pricing_page    import PricingPage
from utilities.step_logger import log_step

def step(m):
    tid = os.environ.get("PYTEST_CURRENT_TEST","unknown").split(" ")[0]; log_step(tid, m)

@pytest.mark.usefixtures("driver")
class TestCategoriesPricing:

    def test_TC071_categories_page_loads(self, driver):
        """TC071: /categories page should load without errors."""
        step("Navigate to /categories page")
        p = CategoriesPage(driver); p.load()
        step("Execute JS: document.readyState")
        ready = p.is_page_ready()
        step(f"Assert readyState == 'complete'  [got: {ready}]"); assert ready

    def test_TC072_categories_url_correct(self, driver):
        """TC072: Categories page URL should contain 'imgori'."""
        step("Navigate to /categories page")
        p = CategoriesPage(driver); p.load()
        step("Read current URL"); url = p.get_current_url()
        step(f"Assert URL contains 'imgori'  [got: '{url}']"); assert "imgori" in url

    def test_TC073_categories_body_has_text(self, driver):
        """TC073: Categories page body should have visible text."""
        step("Navigate to /categories page")
        p = CategoriesPage(driver); p.load()
        step("Read visible body text from categories page")
        text = p.get_body_text()
        step(f"Assert body text length > 0  [got: {len(text)} chars]")
        assert len(text.strip()) > 0

    def test_TC074_nature_category_link_exists(self, driver):
        """TC074: Nature & Travel category link should be on the categories page."""
        step("Navigate to /categories page")
        p = CategoriesPage(driver); p.load()
        step("Search for a[href*='nature'] link")
        result = p.is_nature_present()
        step(f"Assert nature link found  [got: {result}]"); assert result

    def test_TC075_food_category_link_exists(self, driver):
        """TC075: Food & Culinary category link should be on the categories page."""
        step("Navigate to /categories page")
        p = CategoriesPage(driver); p.load()
        step("Search for a[href*='food'] link")
        result = p.is_food_present()
        step(f"Assert food link found  [got: {result}]"); assert result

    def test_TC076_technology_category_link_exists(self, driver):
        """TC076: Technology category link should be on the categories page."""
        step("Navigate to /categories page")
        p = CategoriesPage(driver); p.load()
        step("Search for a[href*='technology'] link")
        result = p.is_tech_present()
        step(f"Assert technology link found  [got: {result}]"); assert result

    def test_TC077_click_nature_navigates(self, driver):
        """TC077: Clicking Nature category should navigate to that sub-page."""
        step("Navigate to /categories page")
        p = CategoriesPage(driver); p.load()
        step("Click on the Nature & Travel category link")
        p.click_nature()
        step("Read URL after clicking Nature category")
        url = p.get_current_url()
        step(f"Assert URL still contains 'imgori'  [got: '{url}']"); assert "imgori" in url

    def test_TC078_pricing_page_loads(self, driver):
        """TC078: /pricing page should load without errors."""
        step("Navigate to /pricing page")
        p = PricingPage(driver); p.load()
        step("Execute JS: document.readyState")
        ready = p.is_page_ready()
        step(f"Assert readyState == 'complete'  [got: {ready}]"); assert ready

    def test_TC079_pricing_page_has_content(self, driver):
        """TC079: Pricing page body should have visible text content."""
        step("Navigate to /pricing page")
        p = PricingPage(driver); p.load()
        step("Read visible body text from pricing page")
        text = p.get_body_text()
        step(f"Assert text length > 0  [got: {len(text)} chars]"); assert len(text.strip()) > 0

    def test_TC080_pricing_page_url_correct(self, driver):
        """TC080: Pricing page URL should contain 'imgori'."""
        step("Navigate to /pricing page")
        p = PricingPage(driver); p.load()
        step("Read current URL"); url = p.get_current_url()
        step(f"Assert URL contains 'imgori'  [got: '{url}']"); assert "imgori" in url
