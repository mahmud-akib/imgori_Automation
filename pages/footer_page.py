"""pages/footer_page.py  –  Imgori Footer POM (used across all pages)"""
from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class FooterPage(BasePage):
    FOOTER           = (By.TAG_NAME, "footer")
    FOOTER_LOGO      = (By.CSS_SELECTOR, "footer img")
    FOOTER_DESC      = (By.CSS_SELECTOR, "footer p")
    BROWSE_LINK      = (By.CSS_SELECTOR, "a[href='/browse']")
    CATEGORIES_LINK  = (By.CSS_SELECTOR, "footer a[href='/categories']")
    PRICING_LINK     = (By.CSS_SELECTOR, "footer a[href='/pricing']")
    LICENSE_LINK     = (By.CSS_SELECTOR, "a[href='/license']")
    SUPPORT_LINK     = (By.CSS_SELECTOR, "a[href='/support']")
    CONTRIBUTOR_LINK = (By.CSS_SELECTOR, "a[href='/contributor']")
    TERMS_LINK       = (By.CSS_SELECTOR, "a[href='/terms-conditions']")
    PRIVACY_LINK     = (By.CSS_SELECTOR, "a[href='/privacy-policy']")
    REFUND_LINK      = (By.CSS_SELECTOR, "a[href='/refund-policy']")
    FAQ_LINK         = (By.CSS_SELECTOR, "a[href='/faq']")
    NEWSLETTER_INPUT = (By.CSS_SELECTOR, "footer input[type='email'], footer input[placeholder*='email' i], "
                                          "footer input[placeholder*='subscribe' i]")
    NEWSLETTER_BTN   = (By.CSS_SELECTOR, "footer button[type='submit'], footer button")
    COPYRIGHT        = (By.CSS_SELECTOR, "footer p, [class*='copyright']")
    ALL_FOOTER_LINKS = (By.CSS_SELECTOR, "footer a")

    def __init__(self, driver):
        super().__init__(driver)

    def is_footer_present(self):       return len(self.driver.find_elements(*self.FOOTER)) > 0
    def is_footer_logo_present(self):  return len(self.driver.find_elements(*self.FOOTER_LOGO)) > 0
    def get_all_footer_links(self):    return self.driver.find_elements(*self.ALL_FOOTER_LINKS)
    def get_footer_link_count(self):   return len(self.get_all_footer_links())

    def is_browse_link_present(self):      return len(self.driver.find_elements(*self.BROWSE_LINK)) > 0
    def is_license_link_present(self):     return len(self.driver.find_elements(*self.LICENSE_LINK)) > 0
    def is_support_link_present(self):     return len(self.driver.find_elements(*self.SUPPORT_LINK)) > 0
    def is_contributor_link_present(self): return len(self.driver.find_elements(*self.CONTRIBUTOR_LINK)) > 0
    def is_terms_link_present(self):       return len(self.driver.find_elements(*self.TERMS_LINK)) > 0
    def is_privacy_link_present(self):     return len(self.driver.find_elements(*self.PRIVACY_LINK)) > 0
    def is_refund_link_present(self):      return len(self.driver.find_elements(*self.REFUND_LINK)) > 0
    def is_faq_link_present(self):         return len(self.driver.find_elements(*self.FAQ_LINK)) > 0

    def get_newsletter_input(self):
        els = self.driver.find_elements(*self.NEWSLETTER_INPUT)
        return [e for e in els if e.is_displayed()][0] if els else None

    def is_newsletter_present(self): return self.get_newsletter_input() is not None

    def enter_newsletter_email(self, email):
        inp = self.get_newsletter_input()
        if inp: inp.clear(); inp.send_keys(email)

    def click_newsletter_subscribe(self):
        els = self.driver.find_elements(*self.NEWSLETTER_BTN)
        if els: els[0].click(); self.sleep(1)

    def get_copyright_text(self):
        els = self.driver.find_elements(*self.COPYRIGHT)
        return " ".join(e.text for e in els if e.text)

    def scroll_to_footer(self):
        self.scroll_to_bottom()

    def click_footer_link(self, link_locator):
        els = self.driver.find_elements(*link_locator)
        if els: els[0].click(); self.sleep(1)
