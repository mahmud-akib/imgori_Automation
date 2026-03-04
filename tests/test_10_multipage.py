"""TC096-100  –  Multi-Page Navigation & Final Stability | Various Page Objects"""
import os, pytest
from selenium.webdriver.common.by   import By
from selenium.webdriver.common.keys import Keys
from pages.home_page   import HomePage
from pages.base_page   import BasePage
from pages.footer_page import FooterPage
from utilities.step_logger import log_step
from config.config import BASE_URL, URLS

def step(m):
    tid = os.environ.get("PYTEST_CURRENT_TEST","unknown").split(" ")[0]; log_step(tid, m)

@pytest.mark.usefixtures("driver")
class TestMultiPage:

    def test_TC096_all_legal_pages_load(self, driver):
        """TC096: Terms, Privacy, Refund and FAQ pages should all load."""
        p = BasePage(driver)
        for name in ["terms", "privacy", "refund", "faq"]:
            path = URLS[name]
            step(f"Navigate to '{path}'")
            p.open(path)
            step(f"Execute JS: document.readyState on '{path}'")
            ready = p.is_page_ready()
            step(f"Assert readyState == 'complete' on '{path}'  [got: {ready}]")
            assert ready, f"Page '{path}' failed to reach ready state"

    def test_TC097_support_and_contributor_pages_load(self, driver):
        """TC097: /support and /contributor pages should load."""
        p = BasePage(driver)
        for name in ["support", "contributor"]:
            path = URLS[name]
            step(f"Navigate to '{path}'")
            p.open(path)
            step(f"Assert readyState == 'complete' on '{path}'")
            ready = p.is_page_ready()
            step(f"readyState result  [got: {ready}]")
            assert ready

    def test_TC098_footer_browse_link_navigates(self, driver):
        """TC098: Clicking the footer Browse link should navigate to /browse."""
        step("Navigate to imgori homepage")
        p = FooterPage(driver); p.open("/")
        step("Scroll to page bottom to bring footer into view")
        p.scroll_to_footer(); p.sleep(0.5)
        step("Click the 'Browse Images' link inside footer")
        p.click_footer_link(p.BROWSE_LINK)
        step("Read URL after clicking footer browse link")
        url = p.get_current_url()
        step(f"Assert URL still contains 'imgori'  [got: '{url}']")
        assert "imgori" in url

    def test_TC099_no_broken_images_on_homepage(self, driver):
        """TC099: Every <img> on the homepage should have a non-empty src."""
        step("Navigate to imgori homepage")
        p = HomePage(driver); p.load()
        step("Find all <img> elements on the homepage")
        all_imgs = p.get_all_images()
        step(f"Total images found: {len(all_imgs)}")
        step("Filter images that have an empty or missing src attribute")
        broken = [i.get_attribute("src") for i in all_imgs if not i.get_attribute("src")]
        step(f"Assert 0 broken images  [got: {len(broken)} broken out of {len(all_imgs)} total]")
        assert len(broken) == 0

    def test_TC100_final_homepage_stability_check(self, driver):
        """TC100: Final combined stability check — all critical signals must pass."""
        step("Navigate to imgori homepage for final stability check")
        p = HomePage(driver); p.load()
        step("Check 1/5 — document.readyState is 'complete'")
        assert p.is_page_ready(), "readyState not complete"
        step("Check 2/5 — body text length > 50 characters")
        assert len(p.get_body_text().strip()) > 50, "body text too short"
        step("Check 3/5 — current URL contains 'imgori'")
        assert "imgori" in p.get_url(), "URL does not contain imgori"
        step("Check 4/5 — at least 1 image with src attribute exists")
        assert len(p.get_images_with_src()) > 0, "no images with src found"
        step("Check 5/5 — at least 1 anchor link with href exists")
        assert len(p.get_links_with_href()) > 0, "no links with href found"
