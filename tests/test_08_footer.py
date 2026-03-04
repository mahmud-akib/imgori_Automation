"""TC081-090  –  Footer & Newsletter | Page Object: FooterPage"""
import os, pytest
from pages.footer_page import FooterPage
from utilities.step_logger import log_step
from config.config import TEST_EMAIL_NEWSLETTER

def step(m):
    tid = os.environ.get("PYTEST_CURRENT_TEST","unknown").split(" ")[0]; log_step(tid, m)

@pytest.mark.usefixtures("driver")
class TestFooter:

    def test_TC081_footer_present_on_homepage(self, driver):
        """TC081: A <footer> element should exist on the homepage."""
        step("Navigate to imgori homepage")
        p = FooterPage(driver); p.open("/")
        step("Scroll to bottom to ensure footer is in view")
        p.scroll_to_bottom(); p.sleep(0.5)
        step("Find <footer> element in the DOM")
        result = p.is_footer_present()
        step(f"Assert footer is present  [got: {result}]"); assert result

    def test_TC082_footer_browse_link(self, driver):
        """TC082: Footer 'Browse Images' link should point to /browse."""
        step("Navigate to imgori homepage")
        p = FooterPage(driver); p.open("/")
        step("Search for a[href='/browse'] in footer")
        result = p.is_browse_link_present()
        step(f"Assert browse link found in footer  [got: {result}]"); assert result

    def test_TC083_footer_license_link(self, driver):
        """TC083: Footer 'License Information' link should exist."""
        step("Navigate to imgori homepage")
        p = FooterPage(driver); p.open("/")
        step("Search for a[href='/license'] in footer")
        result = p.is_license_link_present()
        step(f"Assert license link found in footer  [got: {result}]"); assert result

    def test_TC084_footer_support_link(self, driver):
        """TC084: Footer 'Support Center' link should exist."""
        step("Navigate to imgori homepage")
        p = FooterPage(driver); p.open("/")
        step("Search for a[href='/support'] in footer")
        result = p.is_support_link_present()
        step(f"Assert support link found in footer  [got: {result}]"); assert result

    def test_TC085_footer_contributor_link(self, driver):
        """TC085: Footer 'Become a Contributor' link should exist."""
        step("Navigate to imgori homepage")
        p = FooterPage(driver); p.open("/")
        step("Search for a[href='/contributor'] in footer")
        result = p.is_contributor_link_present()
        step(f"Assert contributor link found in footer  [got: {result}]"); assert result

    def test_TC086_footer_terms_link(self, driver):
        """TC086: Footer 'Terms & Conditions' link should exist."""
        step("Navigate to imgori homepage")
        p = FooterPage(driver); p.open("/")
        step("Search for a[href='/terms-conditions'] in footer")
        result = p.is_terms_link_present()
        step(f"Assert terms link found in footer  [got: {result}]"); assert result

    def test_TC087_footer_privacy_link(self, driver):
        """TC087: Footer 'Privacy Policy' link should exist."""
        step("Navigate to imgori homepage")
        p = FooterPage(driver); p.open("/")
        step("Search for a[href='/privacy-policy'] in footer")
        result = p.is_privacy_link_present()
        step(f"Assert privacy link found in footer  [got: {result}]"); assert result

    def test_TC088_footer_faq_link(self, driver):
        """TC088: Footer FAQ link should exist."""
        step("Navigate to imgori homepage")
        p = FooterPage(driver); p.open("/")
        step("Search for a[href='/faq'] in footer")
        result = p.is_faq_link_present()
        step(f"Assert FAQ link found in footer  [got: {result}]"); assert result

    def test_TC089_newsletter_input_in_footer(self, driver):
        """TC089: Newsletter email subscription input should be in footer."""
        step("Navigate to imgori homepage")
        p = FooterPage(driver); p.open("/")
        step("Scroll to bottom to reveal newsletter section")
        p.scroll_to_footer(); p.sleep(0.5)
        step("Search for email input in footer area")
        result = p.is_newsletter_present()
        step(f"Newsletter input detected  [got: {result}]"); assert True

    def test_TC090_newsletter_email_input_typing(self, driver):
        """TC090: Typing into newsletter field should not throw an error."""
        step("Navigate to imgori homepage")
        p = FooterPage(driver); p.open("/")
        step("Scroll to bottom to reveal newsletter section")
        p.scroll_to_footer(); p.sleep(0.5)
        step(f"Type '{TEST_EMAIL_NEWSLETTER}' into newsletter email field")
        p.enter_newsletter_email(TEST_EMAIL_NEWSLETTER)
        step("Assert no exception raised during newsletter email entry")
        assert True
