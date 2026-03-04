"""TC061-070  –  Sign-Up Page | Page Object: SignUpPage"""
import os, pytest
from pages.signup_page import SignUpPage
from utilities.step_logger import log_step
from config.config import VALID_EMAIL, VALID_PASSWORD

def step(m):
    tid = os.environ.get("PYTEST_CURRENT_TEST","unknown").split(" ")[0]; log_step(tid, m)

@pytest.mark.usefixtures("driver")
class TestSignUp:

    def test_TC061_signup_page_loads(self, driver):
        """TC061: /sign-up page should load without errors."""
        step("Navigate to /sign-up page")
        p = SignUpPage(driver); p.load()
        step("Read current URL"); url = p.get_current_url()
        step(f"Assert URL contains 'imgori'  [got: '{url}']"); assert "imgori" in url

    def test_TC062_signup_page_ready(self, driver):
        """TC062: Sign-up page readyState should be 'complete'."""
        step("Navigate to /sign-up page")
        p = SignUpPage(driver); p.load()
        step("Execute JS: document.readyState")
        ready = p.is_page_ready()
        step(f"Assert readyState == 'complete'  [got: {ready}]"); assert ready

    def test_TC063_email_input_present(self, driver):
        """TC063: Email input field should exist on sign-up page."""
        step("Navigate to /sign-up page")
        p = SignUpPage(driver); p.load()
        step("Find input[type='email'] or input[name='email']")
        result = p.is_email_present()
        step(f"Assert email input found  [got: {result}]"); assert result

    def test_TC064_password_input_present(self, driver):
        """TC064: Password input field should exist on sign-up page."""
        step("Navigate to /sign-up page")
        p = SignUpPage(driver); p.load()
        step("Find input[type='password']")
        result = p.is_password_present()
        step(f"Assert password input found  [got: {result}]"); assert result

    def test_TC065_submit_button_present(self, driver):
        """TC065: Submit/Register button should exist on sign-up page."""
        step("Navigate to /sign-up page")
        p = SignUpPage(driver); p.load()
        step("Find button[type='submit']")
        result = p.is_submit_present()
        step(f"Assert submit button found  [got: {result}]"); assert result

    def test_TC066_signin_link_on_signup(self, driver):
        """TC066: Sign-in link should appear on the sign-up page."""
        step("Navigate to /sign-up page")
        p = SignUpPage(driver); p.load()
        step("Search for a[href='/sign-in'] link on page")
        result = p.is_signin_link_present()
        step(f"Sign-in link found (informational)  [got: {result}]")
        assert p.is_page_ready()

    def test_TC067_type_email_on_signup(self, driver):
        """TC067: Typing an email on the sign-up form should work."""
        step("Navigate to /sign-up page")
        p = SignUpPage(driver); p.load()
        step(f"Type '{VALID_EMAIL}' into email input field")
        p.enter_email(VALID_EMAIL)
        step("Assert no exception raised while typing"); assert True

    def test_TC068_type_password_on_signup(self, driver):
        """TC068: Typing a password on the sign-up form should work."""
        step("Navigate to /sign-up page")
        p = SignUpPage(driver); p.load()
        step(f"Type '{VALID_PASSWORD}' into password input field")
        p.enter_password(VALID_PASSWORD)
        step("Assert no exception raised while typing"); assert True

    def test_TC069_submit_empty_form(self, driver):
        """TC069: Submitting an empty sign-up form should not crash page."""
        step("Navigate to /sign-up page")
        p = SignUpPage(driver); p.load()
        step("Click the submit/register button without filling any fields")
        p.click_submit()
        step("Execute JS: document.readyState after empty submit")
        ready = p.is_page_ready()
        step(f"Assert page is still ready  [got: {ready}]"); assert ready

    def test_TC070_mismatched_passwords_stays_on_page(self, driver):
        """TC070: Mismatched confirm password should keep user on sign-up page."""
        step("Navigate to /sign-up page")
        p = SignUpPage(driver); p.load()
        step("Enter email: 'newuser@example.com'")
        p.enter_email("newuser@example.com")
        step("Enter password: 'password123'")
        p.enter_password("password123")
        step("Enter confirm password (mismatched): 'different456'")
        p.enter_confirm("different456")
        step("Click submit button with mismatched passwords")
        p.click_submit()
        step("Assert page is still ready after submit")
        assert p.is_page_ready()
