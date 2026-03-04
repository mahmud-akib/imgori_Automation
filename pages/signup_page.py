"""pages/signup_page.py  –  Imgori Sign-Up page POM"""
from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class SignUpPage(BasePage):
    NAME_INPUT      = (By.CSS_SELECTOR, "input[name='name'], input[placeholder*='name' i], input[type='text']:first-of-type")
    EMAIL_INPUT     = (By.CSS_SELECTOR, "input[type='email'], input[name='email']")
    PASSWORD_INPUT  = (By.CSS_SELECTOR, "input[type='password']:first-of-type, input[name='password']")
    CONFIRM_PWD     = (By.CSS_SELECTOR, "input[name='password_confirmation'], input[name='confirm'], input[type='password']:nth-of-type(2)")
    SUBMIT_BTN      = (By.CSS_SELECTOR, "button[type='submit'], input[type='submit']")
    SIGNIN_LINK     = (By.CSS_SELECTOR, "a[href='/sign-in'], a[href*='login']")
    ERROR_MSG       = (By.CSS_SELECTOR, "[class*='error' i],[class*='alert' i]")
    PAGE_HEADING    = (By.CSS_SELECTOR, "h1, h2")
    TERMS_CHECKBOX  = (By.CSS_SELECTOR, "input[type='checkbox'][name*='terms' i], input[id*='terms' i]")

    def __init__(self, driver):
        super().__init__(driver)

    def load(self):
        self.open("/sign-up"); return self

    def enter_name(self, name):
        els = self.driver.find_elements(*self.NAME_INPUT)
        if els: els[0].clear(); els[0].send_keys(name)

    def enter_email(self, email):
        els = self.driver.find_elements(*self.EMAIL_INPUT)
        if els: els[0].clear(); els[0].send_keys(email)

    def enter_password(self, pwd):
        els = self.driver.find_elements(*self.PASSWORD_INPUT)
        if els: els[0].clear(); els[0].send_keys(pwd)

    def enter_confirm(self, pwd):
        els = self.driver.find_elements(*self.CONFIRM_PWD)
        if els: els[0].clear(); els[0].send_keys(pwd)

    def click_submit(self):
        els = self.driver.find_elements(*self.SUBMIT_BTN)
        if els: els[0].click(); self.sleep(1)

    def sign_up(self, name, email, pwd, confirm=None):
        self.enter_name(name); self.enter_email(email)
        self.enter_password(pwd); self.enter_confirm(confirm or pwd)
        self.click_submit()

    def is_name_present(self):     return len(self.driver.find_elements(*self.NAME_INPUT)) > 0
    def is_email_present(self):    return len(self.driver.find_elements(*self.EMAIL_INPUT)) > 0
    def is_password_present(self): return len(self.driver.find_elements(*self.PASSWORD_INPUT)) > 0
    def is_submit_present(self):   return len(self.driver.find_elements(*self.SUBMIT_BTN)) > 0
    def is_signin_link_present(self): return len(self.driver.find_elements(*self.SIGNIN_LINK)) > 0
    def has_error(self):           return len(self.driver.find_elements(*self.ERROR_MSG)) > 0
    def get_heading(self):
        els = self.driver.find_elements(*self.PAGE_HEADING)
        return els[0].text if els else ""
