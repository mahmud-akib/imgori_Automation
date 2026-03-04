"""pages/signin_page.py  –  Imgori Sign-In page POM"""
from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class SignInPage(BasePage):
    EMAIL_INPUT    = (By.CSS_SELECTOR, "input[type='email'], input[name='email']")
    PASSWORD_INPUT = (By.CSS_SELECTOR, "input[type='password']")
    SUBMIT_BTN     = (By.CSS_SELECTOR, "button[type='submit'], input[type='submit']")
    SIGNUP_LINK    = (By.CSS_SELECTOR, "a[href='/sign-up'], a[href*='signup'], a[href*='register']")
    ERROR_MSG      = (By.CSS_SELECTOR, "[class*='error' i],[class*='alert' i],[class*='invalid' i]")
    FORGOT_LINK    = (By.CSS_SELECTOR, "a[href*='forgot'], a[href*='reset']")
    PAGE_HEADING   = (By.CSS_SELECTOR, "h1, h2")
    GOOGLE_BTN     = (By.CSS_SELECTOR, "button[class*='google' i], a[class*='google' i], [aria-label*='google' i]")
    SHOW_PASS_BTN  = (By.CSS_SELECTOR, "button[aria-label*='password' i], [class*='eye' i], [class*='show-pass' i]")

    def __init__(self, driver):
        super().__init__(driver)

    def load(self):
        self.open("/sign-in"); return self

    def enter_email(self, email):
        els = self.driver.find_elements(*self.EMAIL_INPUT)
        if els: els[0].clear(); els[0].send_keys(email)

    def enter_password(self, pwd):
        els = self.driver.find_elements(*self.PASSWORD_INPUT)
        if els: els[0].clear(); els[0].send_keys(pwd)

    def click_submit(self):
        els = self.driver.find_elements(*self.SUBMIT_BTN)
        if els: els[0].click(); self.sleep(1)

    def sign_in(self, email, pwd):
        self.enter_email(email); self.enter_password(pwd); self.click_submit()

    def is_email_present(self):     return len(self.driver.find_elements(*self.EMAIL_INPUT)) > 0
    def is_password_present(self):  return len(self.driver.find_elements(*self.PASSWORD_INPUT)) > 0
    def is_submit_present(self):    return len(self.driver.find_elements(*self.SUBMIT_BTN)) > 0
    def is_signup_link_present(self): return len(self.driver.find_elements(*self.SIGNUP_LINK)) > 0
    def is_forgot_link_present(self): return len(self.driver.find_elements(*self.FORGOT_LINK)) > 0
    def has_error(self):            return len(self.driver.find_elements(*self.ERROR_MSG)) > 0
    def get_error_text(self):
        els = self.driver.find_elements(*self.ERROR_MSG)
        return els[0].text if els else ""

    def get_heading(self):
        els = self.driver.find_elements(*self.PAGE_HEADING)
        return els[0].text if els else ""

    def get_email_value(self):
        els = self.driver.find_elements(*self.EMAIL_INPUT)
        return els[0].get_attribute("value") if els else ""

    def is_password_masked(self):
        els = self.driver.find_elements(*self.PASSWORD_INPUT)
        return els[0].get_attribute("type") == "password" if els else True
