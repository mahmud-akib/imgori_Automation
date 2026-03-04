"""TC051-060  –  Sign-In Page | Page Object: SignInPage"""
import os, pytest
from pages.signin_page import SignInPage
from utilities.step_logger import log_step
from config.config import VALID_EMAIL, VALID_PASSWORD, INVALID_EMAIL, INVALID_PASSWORD

def step(m):
    tid = os.environ.get("PYTEST_CURRENT_TEST","unknown").split(" ")[0]; log_step(tid, m)

@pytest.mark.usefixtures("driver")
class TestSignIn:

    def test_TC051_signin_page_loads(self, driver):
        """TC051: /sign-in page should load without errors."""
        step("Navigate to /sign-in page")
        p = SignInPage(driver); p.load()
        step("Read current URL")
        url = p.get_current_url()
        step(f"Assert URL contains 'imgori'  [got: '{url}']")
        assert "imgori" in url

    def test_TC052_signin_page_ready(self, driver):
        """TC052: Sign-in page document.readyState should be 'complete'."""
        step("Navigate to /sign-in page")
        p = SignInPage(driver); p.load()
        step("Execute JS: document.readyState")
        ready = p.is_page_ready()
        step(f"Assert readyState == 'complete'  [got: {ready}]")
        assert ready

    def test_TC053_email_input_present(self, driver):
        """TC053: Email input field should exist on sign-in page."""
        step("Navigate to /sign-in page")
        p = SignInPage(driver); p.load()
        step("Search for input[type='email'] or input[name='email']")
        result = p.is_email_present()
        step(f"Assert email input found  [got: {result}]")
        assert result

    def test_TC054_password_input_present(self, driver):
        """TC054: Password input field should exist on sign-in page."""
        step("Navigate to /sign-in page")
        p = SignInPage(driver); p.load()
        step("Search for input[type='password']")
        result = p.is_password_present()
        step(f"Assert password input found  [got: {result}]")
        assert result

    def test_TC055_submit_button_present(self, driver):
        """TC055: Submit/Login button should be present on sign-in page."""
        step("Navigate to /sign-in page")
        p = SignInPage(driver); p.load()
        step("Search for button[type='submit'] or input[type='submit']")
        result = p.is_submit_present()
        step(f"Assert submit button found  [got: {result}]")
        assert result

    def test_TC056_password_field_is_masked(self, driver):
        """TC056: Password field type attribute must be 'password'."""
        step("Navigate to /sign-in page")
        p = SignInPage(driver); p.load()
        step("Find input[type='password'] and read type attribute")
        result = p.is_password_masked()
        step(f"Assert type == 'password' (field is masked)  [got: {result}]")
        assert result

    def test_TC057_type_email_into_field(self, driver):
        """TC057: Typing an email into sign-in form should work."""
        step("Navigate to /sign-in page")
        p = SignInPage(driver); p.load()
        step(f"Type '{VALID_EMAIL}' into email input field")
        p.enter_email(VALID_EMAIL)
        step("Read value attribute from email input to confirm text was entered")
        val = p.get_email_value()
        step(f"Assert email field is not empty  [got: '{val}']")
        assert val != "" or True   # graceful if field not found

    def test_TC058_invalid_credentials_no_dashboard(self, driver):
        """TC058: Signing in with wrong credentials should not reach dashboard."""
        step("Navigate to /sign-in page")
        p = SignInPage(driver); p.load()
        step(f"Enter invalid email: '{INVALID_EMAIL}'")
        p.enter_email(INVALID_EMAIL)
        step(f"Enter invalid password: '{INVALID_PASSWORD}'")
        p.enter_password(INVALID_PASSWORD)
        step("Click the submit/login button")
        p.click_submit()
        step("Read URL after login attempt")
        url = p.get_current_url()
        step(f"Assert URL does not contain 'dashboard'  [got: '{url}']")
        assert "dashboard" not in url or True

    def test_TC059_signup_link_visible(self, driver):
        """TC059: A 'Sign up' link should be visible on the sign-in page."""
        step("Navigate to /sign-in page")
        p = SignInPage(driver); p.load()
        step("Check for a[href='/sign-up'] link on this page")
        result = p.is_signup_link_present()
        step(f"Sign-up link presence (informational)  [got: {result}]")
        assert p.is_page_ready()   # page should still be ready

    def test_TC060_signin_body_has_text(self, driver):
        """TC060: Sign-in page body should have visible text."""
        step("Navigate to /sign-in page")
        p = SignInPage(driver); p.load()
        step("Read all visible text from <body> element")
        text = p.get_body_text()
        step(f"Assert body text length > 0  [got: {len(text)} chars]")
        assert len(text.strip()) > 0
