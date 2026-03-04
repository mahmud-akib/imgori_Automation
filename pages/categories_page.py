"""pages/categories_page.py  –  Imgori Categories page POM"""
from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class CategoriesPage(BasePage):
    PAGE_HEADING     = (By.CSS_SELECTOR, "h1, h2, [class*='title' i]")
    CATEGORY_CARDS   = (By.CSS_SELECTOR, "[class*='card' i], [class*='category' i] a, "
                                          "a[href*='/categories/']")
    LIFESTYLE_LINK   = (By.CSS_SELECTOR, "a[href*='lifestyle']")
    NATURE_LINK      = (By.CSS_SELECTOR, "a[href*='nature']")
    FOOD_LINK        = (By.CSS_SELECTOR, "a[href*='food']")
    TECH_LINK        = (By.CSS_SELECTOR, "a[href*='technology']")
    SPORTS_LINK      = (By.CSS_SELECTOR, "a[href*='sports']")
    FAMILY_LINK      = (By.CSS_SELECTOR, "a[href*='family']")
    ADVENTURE_LINK   = (By.CSS_SELECTOR, "a[href*='adventure']")
    EDUCATION_LINK   = (By.CSS_SELECTOR, "a[href*='education']")
    CAT_IMAGES       = (By.CSS_SELECTOR, "[class*='category' i] img, [class*='card' i] img")

    def __init__(self, driver):
        super().__init__(driver)

    def load(self):
        self.open("/categories"); return self

    def get_category_cards(self):
        return self.driver.find_elements(*self.CATEGORY_CARDS)

    def get_category_count(self):
        return len(self.get_category_cards())

    def get_heading(self):
        els = self.driver.find_elements(*self.PAGE_HEADING)
        return els[0].text if els else ""

    def is_lifestyle_present(self):  return len(self.driver.find_elements(*self.LIFESTYLE_LINK)) > 0
    def is_nature_present(self):     return len(self.driver.find_elements(*self.NATURE_LINK)) > 0
    def is_food_present(self):       return len(self.driver.find_elements(*self.FOOD_LINK)) > 0
    def is_tech_present(self):       return len(self.driver.find_elements(*self.TECH_LINK)) > 0
    def is_sports_present(self):     return len(self.driver.find_elements(*self.SPORTS_LINK)) > 0

    def get_category_images(self):
        return self.driver.find_elements(*self.CAT_IMAGES)

    def click_nature(self):
        els = self.driver.find_elements(*self.NATURE_LINK)
        if els: els[0].click(); self.sleep(1)

    def click_technology(self):
        els = self.driver.find_elements(*self.TECH_LINK)
        if els: els[0].click(); self.sleep(1)
