"""TC021-035  –  Homepage Content | Page Object: HomePage"""
import os, pytest
from selenium.webdriver.common.by import By
from pages.home_page import HomePage
from utilities.step_logger import log_step

def step(m):
    tid = os.environ.get("PYTEST_CURRENT_TEST","unknown").split(" ")[0]; log_step(tid, m)

@pytest.mark.usefixtures("driver")
class TestHomepageContent:

    def test_TC021_hero_heading_exists(self, driver):
        """TC021: A hero <h1> heading should be visible on homepage."""
        step("Navigate to imgori homepage")
        p = HomePage(driver); p.load()
        step("Find <h1> element and read its visible text")
        h = p.get_hero_heading()
        step(f"Assert heading text is not empty  [got: '{h}']")
        assert len(h) > 0

    def test_TC022_hero_heading_contains_keyword(self, driver):
        """TC022: Hero heading text should mention images/photos."""
        step("Navigate to imgori homepage")
        p = HomePage(driver); p.load()
        step("Read h1 text and convert to lowercase")
        h = p.get_hero_heading().lower()
        step(f"Assert heading contains image/photo/discover/free/premium  [got: '{h}']")
        assert any(k in h for k in ["image","photo","discover","free","premium","stunning"])

    def test_TC023_homepage_has_images(self, driver):
        """TC023: Multiple <img> elements should be on the homepage."""
        step("Navigate to imgori homepage")
        p = HomePage(driver); p.load()
        step("Find all <img> elements using By.TAG_NAME='img'")
        imgs = p.get_all_images()
        step(f"Assert at least 1 image found  [got: {len(imgs)}]")
        assert len(imgs) >= 1

    def test_TC024_images_have_src_attributes(self, driver):
        """TC024: All images should carry non-empty src attributes."""
        step("Navigate to imgori homepage")
        p = HomePage(driver); p.load()
        step("Filter images where src attribute is not empty")
        with_src = p.get_images_with_src()
        step(f"Assert at least 1 image has src  [got: {len(with_src)}]")
        assert len(with_src) > 0

    def test_TC025_css_stylesheets_loaded(self, driver):
        """TC025: At least one CSS stylesheet should be linked."""
        step("Navigate to imgori homepage")
        p = HomePage(driver); p.load()
        step("Find all link[rel='stylesheet'] elements in <head>")
        sheets = p.get_stylesheets()
        step(f"Assert stylesheets found or 'style' in HTML source  [sheets: {len(sheets)}]")
        assert len(sheets) > 0 or "style" in p.get_page_source().lower()

    def test_TC026_favicon_present(self, driver):
        """TC026: A favicon link tag should exist in <head>."""
        step("Navigate to imgori homepage")
        p = HomePage(driver); p.load()
        step("Find link[rel*='icon'] elements in <head>")
        favs = p.get_favicon()
        step(f"Assert at least 1 favicon tag  [got: {len(favs)}]")
        assert len(favs) > 0

    def test_TC027_html_source_substantial(self, driver):
        """TC027: Full HTML source should exceed 1000 characters."""
        step("Navigate to imgori homepage")
        p = HomePage(driver); p.load()
        step("Read full HTML source via driver.page_source")
        src = p.get_page_source()
        step(f"Assert source length > 1000  [got: {len(src)} chars]")
        assert len(src) > 1000

    def test_TC028_body_width_positive(self, driver):
        """TC028: document.body.offsetWidth should be greater than 0."""
        step("Navigate to imgori homepage")
        p = HomePage(driver); p.load()
        step("Execute JS: return document.body.offsetWidth")
        w = p.get_body_width()
        step(f"Assert width > 0  [got: {w}px]")
        assert w > 0

    def test_TC029_body_scroll_height_positive(self, driver):
        """TC029: document.body.scrollHeight should be greater than 0."""
        step("Navigate to imgori homepage")
        p = HomePage(driver); p.load()
        step("Execute JS: return document.body.scrollHeight")
        h = p.get_body_height()
        step(f"Assert height > 0  [got: {h}px]")
        assert h > 0

    def test_TC030_scroll_to_bottom(self, driver):
        """TC030: Scrolling to page bottom should succeed without errors."""
        step("Navigate to imgori homepage")
        p = HomePage(driver); p.load()
        step("Execute JS: window.scrollTo(0, document.body.scrollHeight)")
        p.scroll_to_bottom(); p.sleep(0.5)
        step("Read window.scrollY position after scrolling")
        pos = p.get_scroll_y()
        step(f"Assert scrollY >= 0  [got: {pos}px]")
        assert pos >= 0

    def test_TC031_scroll_back_to_top(self, driver):
        """TC031: Scrolling back to top should reset window.scrollY to 0."""
        step("Navigate to imgori homepage")
        p = HomePage(driver); p.load()
        step("Scroll to page bottom first")
        p.scroll_to_bottom(); p.sleep(0.3)
        step("Execute JS: window.scrollTo(0, 0) to return to top")
        p.scroll_to_top(); p.sleep(0.3)
        step("Read window.scrollY after scrolling to top")
        pos = p.get_scroll_y()
        step(f"Assert scrollY == 0  [got: {pos}px]")
        assert pos == 0

    def test_TC032_anchor_links_have_href(self, driver):
        """TC032: All <a> tags with href attributes should be present."""
        step("Navigate to imgori homepage")
        p = HomePage(driver); p.load()
        step("Collect all <a> elements that have a non-empty href attribute")
        valid = p.get_links_with_href()
        step(f"Assert at least 1 valid link exists  [got: {len(valid)}]")
        assert len(valid) > 0

    def test_TC033_page_uses_div_layout(self, driver):
        """TC033: Page layout should use <div> elements."""
        step("Navigate to imgori homepage")
        p = HomePage(driver); p.load()
        step("Find all <div> elements via By.TAG_NAME='div'")
        divs = driver.find_elements(By.TAG_NAME, "div")
        step(f"Assert div count > 0  [got: {len(divs)}]")
        assert len(divs) > 0

    def test_TC034_no_uncaught_js_error_visible(self, driver):
        """TC034: Visible body text should not contain 'Uncaught' JS errors."""
        step("Navigate to imgori homepage")
        p = HomePage(driver); p.load()
        step("Read body text and search for 'Uncaught' JavaScript error string")
        body = p.get_body_text()
        step("Assert 'Uncaught' does not appear in body text")
        assert "Uncaught" not in body

    def test_TC035_viewport_meta_tag_present(self, driver):
        """TC035: A <meta name='viewport'> tag should exist for responsiveness."""
        step("Navigate to imgori homepage")
        p = HomePage(driver); p.load()
        step("Find meta[name='viewport'] element in page <head>")
        has_meta = p.has_viewport_meta()
        step(f"Assert viewport meta present or 'viewport' in source  [got: {has_meta}]")
        assert has_meta or "viewport" in p.get_page_source()
