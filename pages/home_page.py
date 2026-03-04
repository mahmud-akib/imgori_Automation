"""pages/home_page.py  –  imgori.com Homepage POM"""
from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class HomePage(BasePage):
    # Locators
    LOGO             = (By.CSS_SELECTOR, "img[alt='logo'], img[alt='Logo'], .logo img, header img")
    HERO_HEADING     = (By.CSS_SELECTOR, "h1")
    HERO_SUBTEXT     = (By.CSS_SELECTOR, "h1 + p, h1 ~ p, .hero p")
    SEARCH_INPUT     = (By.CSS_SELECTOR, "input[type='search'], input[type='text'], input[placeholder]")
    SEARCH_BUTTON    = (By.CSS_SELECTOR, "button[type='submit'], .search-btn, form button")
    TRENDING_SECTION = (By.CSS_SELECTOR, "[class*='trending'], [class*='Trending']")
    TRENDING_TAGS    = (By.CSS_SELECTOR, "a[href*='nature'], a[href*='business'], a[href*='travel'], "
                                          "a[href*='health'], a[href*='technology'], a[href*='food'], "
                                          "a[href*='people'], a[href*='sports']")
    FILTER_BTN       = (By.CSS_SELECTOR, "button[class*='filter' i], [class*='Filter']")
    ALL_CATEGORIES   = (By.CSS_SELECTOR, "a[href='/categories']")
    NAV_LOGIN        = (By.CSS_SELECTOR, "a[href='/sign-in']")
    NAV_SIGNUP       = (By.CSS_SELECTOR, "a[href='/sign-up']")
    NAV_PRICING      = (By.CSS_SELECTOR, "a[href='/pricing']")
    NAV_CATEGORIES   = (By.CSS_SELECTOR, "a[href='/categories']")
    FOOTER           = (By.TAG_NAME, "footer")
    FOOTER_EXPLORE   = (By.CSS_SELECTOR, "a[href='/browse']")
    FOOTER_TERMS     = (By.CSS_SELECTOR, "a[href='/terms-conditions']")
    FOOTER_PRIVACY   = (By.CSS_SELECTOR, "a[href='/privacy-policy']")
    FOOTER_FAQ       = (By.CSS_SELECTOR, "a[href='/faq']")
    NEWSLETTER_INPUT = (By.CSS_SELECTOR, "input[type='email'], input[placeholder*='email' i], "
                                          "input[placeholder*='newsletter' i], input[placeholder*='subscribe' i]")
    NEWSLETTER_BTN   = (By.CSS_SELECTOR, "button[type='submit']")
    COPYRIGHT        = (By.CSS_SELECTOR, "footer p, [class*='copyright']")
    IMAGE_CARDS      = (By.CSS_SELECTOR, "[class*='card' i] img, [class*='grid' i] img, "
                                          "main img, section img")
    FREE_PREMIUM_TAG = (By.CSS_SELECTOR, "[class*='free' i], [class*='premium' i], "
                                          "[class*='Free'], [class*='Premium']")
    BODY             = (By.TAG_NAME, "body")
    STYLESHEETS      = (By.CSS_SELECTOR, "link[rel='stylesheet']")
    FAVICON          = (By.CSS_SELECTOR, "link[rel*='icon']")
    META_VIEWPORT    = (By.CSS_SELECTOR, "meta[name='viewport']")

    def __init__(self, driver):
        super().__init__(driver)

    def load(self):
        self.open("/")
        return self

    # Page info
    def get_page_title(self):    return self.get_title()
    def get_url(self):           return self.get_current_url()
    def is_https_or_http(self):  return self.get_current_url().startswith("http")
    def is_body_visible(self):   return self.is_element_visible(self.BODY)

    # Logo
    def is_logo_present(self):
        logos = self.driver.find_elements(*self.LOGO)
        self._step(f"Logo images found: {len(logos)}")
        return len(logos) > 0

    def get_logo_src(self):
        logos = self.driver.find_elements(*self.LOGO)
        return logos[0].get_attribute("src") if logos else None

    # Hero
    def get_hero_heading(self):
        els = self.driver.find_elements(*self.HERO_HEADING)
        return els[0].text if els else ""

    # Search
    def get_search_input(self):
        els = [e for e in self.driver.find_elements(*self.SEARCH_INPUT) if e.is_displayed()]
        return els[0] if els else None

    def is_search_present(self):   return self.get_search_input() is not None
    def type_search(self, q):
        inp = self.get_search_input()
        if inp: inp.clear(); inp.send_keys(q)

    def clear_search(self):
        inp = self.get_search_input()
        if inp: inp.clear()

    def submit_search(self):
        from selenium.webdriver.common.keys import Keys
        inp = self.get_search_input()
        if inp: inp.send_keys(Keys.RETURN); self.sleep(1)

    def get_search_value(self):
        inp = self.get_search_input()
        return inp.get_attribute("value") if inp else ""

    # Trending
    def get_trending_tags(self):
        return self.driver.find_elements(*self.TRENDING_TAGS)

    def get_trending_count(self):  return len(self.get_trending_tags())

    # Nav
    def click_login(self):    self.click(self.NAV_LOGIN)
    def click_signup(self):   self.click(self.NAV_SIGNUP)
    def click_pricing(self):  self.click(self.NAV_PRICING)

    # Images
    def get_image_cards(self):
        return self.driver.find_elements(*self.IMAGE_CARDS)

    def get_images_with_src(self):
        return [i for i in self.get_all_images() if i.get_attribute("src")]

    def get_links_with_href(self):
        return [l for l in self.get_all_links() if l.get_attribute("href")]

    # Footer
    def get_footer(self):
        return self.driver.find_elements(*self.FOOTER)

    def is_footer_present(self):  return len(self.get_footer()) > 0

    def get_copyright_text(self):
        els = self.driver.find_elements(*self.COPYRIGHT)
        return " ".join(e.text for e in els)

    # Newsletter
    def get_newsletter_input(self):
        els = self.driver.find_elements(*self.NEWSLETTER_INPUT)
        return [e for e in els if e.is_displayed()][0] if els else None

    def is_newsletter_present(self): return self.get_newsletter_input() is not None

    def type_newsletter_email(self, email):
        inp = self.get_newsletter_input()
        if inp: inp.clear(); inp.send_keys(email)

    # Dimensions
    def get_body_width(self):  return self.driver.execute_script("return document.body.offsetWidth")
    def get_body_height(self): return self.driver.execute_script("return document.body.scrollHeight")

    # Misc
    def get_stylesheets(self): return self.driver.find_elements(*self.STYLESHEETS)
    def get_favicon(self):     return self.driver.find_elements(*self.FAVICON)
    def has_viewport_meta(self):
        return len(self.driver.find_elements(*self.META_VIEWPORT)) > 0
