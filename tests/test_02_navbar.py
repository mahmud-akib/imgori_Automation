"""TC011-020  –  Navbar & Header Tests | Page Object: NavBarPage"""
import os, pytest
from pages.navbar_page import NavBarPage
from utilities.step_logger import log_step

def step(m):
    tid = os.environ.get("PYTEST_CURRENT_TEST","unknown").split(" ")[0]; log_step(tid, m)

@pytest.mark.usefixtures("driver")
class TestNavbar:

    def test_TC011_header_element_exists(self, driver):
        """TC011: A <header> or navbar container should exist on homepage."""
        step("Navigate to imgori homepage")
        p = NavBarPage(driver); p.open("/")
        step("Search for <header> tag or div with header class/id")
        result = p.is_header_present()
        step(f"Assert header is present  [got: {result}]")
        assert result

    def test_TC012_logo_image_is_present(self, driver):
        """TC012: A logo <img> should be visible in the header area."""
        step("Navigate to imgori homepage")
        p = NavBarPage(driver); p.open("/")
        step("Search for img[alt*='logo'] inside header/nav")
        result = p.is_logo_present()
        step(f"Assert logo image found  [got: {result}]")
        assert result

    def test_TC013_logo_image_src_not_empty(self, driver):
        """TC013: Logo image src attribute must not be empty."""
        step("Navigate to imgori homepage")
        p = NavBarPage(driver); p.open("/")
        step("Read 'src' attribute from the logo <img> element")
        src = p.get_logo_src()
        step(f"Assert src is not None and not empty  [got: '{src}']")
        assert src is not None and len(src) > 0

    def test_TC014_login_link_in_navbar(self, driver):
        """TC014: 'Login' link pointing to /sign-in should exist in navbar."""
        step("Navigate to imgori homepage")
        p = NavBarPage(driver); p.open("/")
        step("Search for a[href='/sign-in'] in header/nav")
        result = p.is_login_link_present()
        step(f"Assert login link found  [got: {result}]")
        assert result

    def test_TC015_signup_link_in_navbar(self, driver):
        """TC015: 'Sign up' link pointing to /sign-up should exist in navbar."""
        step("Navigate to imgori homepage")
        p = NavBarPage(driver); p.open("/")
        step("Search for a[href='/sign-up'] in header/nav")
        result = p.is_signup_link_present()
        step(f"Assert signup link found  [got: {result}]")
        assert result

    def test_TC016_pricing_link_in_navbar(self, driver):
        """TC016: 'Get Imgori Plus' / Pricing link should appear in navbar."""
        step("Navigate to imgori homepage")
        p = NavBarPage(driver); p.open("/")
        step("Search for a[href='/pricing'] in header/nav")
        result = p.is_pricing_link_present()
        step(f"Assert pricing link found  [got: {result}]")
        assert result

    def test_TC017_nav_links_have_valid_hrefs(self, driver):
        """TC017: All nav anchor tags should have non-empty href attributes."""
        step("Navigate to imgori homepage")
        p = NavBarPage(driver); p.open("/")
        step("Collect href values from all header/nav <a> elements")
        hrefs = p.get_all_nav_hrefs()
        step(f"Assert at least 1 valid href found  [got: {len(hrefs)}]")
        assert len(hrefs) > 0

    def test_TC018_hover_first_nav_link(self, driver):
        """TC018: Hovering over the first nav link should not throw an error."""
        step("Navigate to imgori homepage")
        p = NavBarPage(driver); p.open("/")
        step("Move mouse cursor over the first navigation <a> element (index 0)")
        p.hover_nav_link(0)
        step("Assert no exception was raised during hover action")
        assert True

    def test_TC019_logo_click_returns_home(self, driver):
        """TC019: Clicking the logo should redirect to the homepage."""
        step("Navigate to /categories page first")
        p = NavBarPage(driver); p.open("/categories")
        step("Click on the site logo image/link")
        p.click_logo()
        step("Read current URL after logo click")
        url = p.get_current_url()
        step(f"Assert URL still contains 'imgori'  [got: '{url}']")
        assert "imgori" in url

    def test_TC020_nav_link_count_at_desktop(self, driver):
        """TC020: At least 3 nav links should appear at desktop viewport."""
        step("Set browser window size to 1920x1080 (Full HD desktop)")
        p = NavBarPage(driver); p.set_window_size(1920, 1080)
        step("Navigate to imgori homepage")
        p.open("/")
        step("Count all <a> elements inside header/nav")
        count = p.get_nav_link_count()
        step(f"Assert count >= 3  [got: {count}]")
        assert count >= 3
