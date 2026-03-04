"""pages/pricing_page.py  –  Imgori Pricing page POM"""
from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class PricingPage(BasePage):
    PAGE_HEADING  = (By.CSS_SELECTOR, "h1, h2")
    PLAN_CARDS    = (By.CSS_SELECTOR, "[class*='plan' i], [class*='price' i], [class*='card' i]")
    FREE_PLAN     = (By.CSS_SELECTOR, "[class*='free' i], [class*='Free']")
    PREMIUM_PLAN  = (By.CSS_SELECTOR, "[class*='premium' i], [class*='Premium'], [class*='plus' i]")
    PLAN_PRICES   = (By.CSS_SELECTOR, "[class*='price' i], [class*='amount' i], "
                                       "span[class*='$'], h3, .price")
    CTA_BTNS      = (By.CSS_SELECTOR, "button, a[href*='sign'], a[href*='checkout'], a[href*='payment']")
    BILLING_TOGGLE= (By.CSS_SELECTOR, "input[type='checkbox'], [class*='toggle' i], [class*='switch' i]")
    FEATURE_LIST  = (By.CSS_SELECTOR, "[class*='feature' i] li, ul li, [class*='check' i]")

    def __init__(self, driver):
        super().__init__(driver)

    def load(self):
        self.open("/pricing"); return self

    def get_heading(self):
        els = self.driver.find_elements(*self.PAGE_HEADING)
        return els[0].text if els else ""

    def get_plan_cards(self):
        return self.driver.find_elements(*self.PLAN_CARDS)

    def get_plan_count(self):
        return len(self.get_plan_cards())

    def is_free_plan_visible(self):
        return len(self.driver.find_elements(*self.FREE_PLAN)) > 0

    def is_premium_plan_visible(self):
        return len(self.driver.find_elements(*self.PREMIUM_PLAN)) > 0

    def get_cta_buttons(self):
        return self.driver.find_elements(*self.CTA_BTNS)

    def get_feature_items(self):
        return self.driver.find_elements(*self.FEATURE_LIST)

    def has_billing_toggle(self):
        return len(self.driver.find_elements(*self.BILLING_TOGGLE)) > 0
