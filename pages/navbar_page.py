"""pages/navbar_page.py  –  Imgori site-wide NavBar POM"""
from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class NavBarPage(BasePage):
    HEADER        = (By.TAG_NAME, "header")
    NAV           = (By.TAG_NAME, "nav")
    LOGO_IMG      = (By.CSS_SELECTOR, "header img, nav img, a img[alt*='logo' i]")
    LOGO_LINK     = (By.CSS_SELECTOR, "header a:first-child, a[href='/']")
    LOGIN_LINK    = (By.CSS_SELECTOR, "a[href='/sign-in']")
    SIGNUP_LINK   = (By.CSS_SELECTOR, "a[href='/sign-up']")
    PRICING_LINK  = (By.CSS_SELECTOR, "a[href='/pricing']")
    CATEGORIES_LK = (By.CSS_SELECTOR, "a[href='/categories']")
    ALL_NAV_LINKS = (By.CSS_SELECTOR, "header a, nav a")
    HAMBURGER     = (By.CSS_SELECTOR, ".hamburger, .menu-toggle, [class*='burger'], [class*='menu-icon']")
    DROPDOWN      = (By.CSS_SELECTOR, "[class*='dropdown'], [class*='submenu']")

    def __init__(self, driver):
        super().__init__(driver)

    def is_header_present(self):
        return (len(self.driver.find_elements(*self.HEADER)) > 0 or
                len(self.driver.find_elements(By.CSS_SELECTOR, "[class*='header' i],[id*='header' i]")) > 0)

    def is_logo_present(self):
        return len(self.driver.find_elements(*self.LOGO_IMG)) > 0

    def get_logo_src(self):
        els = self.driver.find_elements(*self.LOGO_IMG)
        return els[0].get_attribute("src") if els else None

    def click_logo(self):
        try: self.click(self.LOGO_LINK)
        except Exception: pass

    def get_all_nav_links(self):
        return self.driver.find_elements(*self.ALL_NAV_LINKS)

    def get_nav_link_count(self):
        return len(self.get_all_nav_links())

    def get_all_nav_hrefs(self):
        return [l.get_attribute("href") for l in self.get_all_nav_links() if l.get_attribute("href")]

    def hover_nav_link(self, index=0):
        links = self.get_all_nav_links()
        if links and index < len(links):
            try: self.actions.move_to_element(links[index]).perform()
            except Exception: pass

    def is_login_link_present(self):   return len(self.driver.find_elements(*self.LOGIN_LINK)) > 0
    def is_signup_link_present(self):  return len(self.driver.find_elements(*self.SIGNUP_LINK)) > 0
    def is_pricing_link_present(self): return len(self.driver.find_elements(*self.PRICING_LINK)) > 0

    def click_login(self):
        try: self.click(self.LOGIN_LINK)
        except Exception: pass

    def click_signup(self):
        try: self.click(self.SIGNUP_LINK)
        except Exception: pass
