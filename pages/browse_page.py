"""pages/browse_page.py  –  Imgori Browse/Gallery page POM"""
from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class BrowsePage(BasePage):
    SEARCH_INPUT  = (By.CSS_SELECTOR, "input[type='search'], input[type='text'], input[placeholder]")
    FILTER_BTN    = (By.CSS_SELECTOR, "button[class*='filter' i], [class*='Filter'], button[class*='Filters']")
    IMAGE_GRID    = (By.CSS_SELECTOR, "[class*='grid' i], [class*='gallery' i], [class*='masonry' i]")
    IMAGE_CARDS   = (By.CSS_SELECTOR, "[class*='card' i] img, [class*='grid' i] img, main img, figure img")
    LOAD_MORE_BTN = (By.CSS_SELECTOR, "button[class*='load' i], button[class*='more' i], [class*='pagination' i] button")
    LICENSE_FILTER= (By.CSS_SELECTOR, "[class*='license' i], select[name*='license' i]")
    ORIENTATION_F = (By.CSS_SELECTOR, "[class*='orientation' i]")
    FILETYPE_F    = (By.CSS_SELECTOR, "[class*='filetype' i], [class*='file-type' i]")
    COLOR_FILTER  = (By.CSS_SELECTOR, "[class*='color' i]")
    SORT_OPTIONS  = (By.CSS_SELECTOR, "select, [class*='sort' i], [class*='order' i]")
    PAGE_HEADING  = (By.CSS_SELECTOR, "h1, h2")
    IMAGE_COUNT   = (By.CSS_SELECTOR, "[class*='count' i], [class*='result' i]")

    def __init__(self, driver):
        super().__init__(driver)

    def load(self):
        self.open("/browse"); return self

    def get_search_input(self):
        els = [e for e in self.driver.find_elements(*self.SEARCH_INPUT) if e.is_displayed()]
        return els[0] if els else None

    def is_search_present(self):   return self.get_search_input() is not None

    def search_for(self, q):
        from selenium.webdriver.common.keys import Keys
        inp = self.get_search_input()
        if inp: inp.clear(); inp.send_keys(q); inp.send_keys(Keys.RETURN); self.sleep(1)

    def get_image_cards(self):     return self.driver.find_elements(*self.IMAGE_CARDS)
    def get_image_count(self):     return len(self.get_image_cards())
    def is_image_grid_present(self): return len(self.driver.find_elements(*self.IMAGE_GRID)) > 0
    def has_filter_button(self):   return len(self.driver.find_elements(*self.FILTER_BTN)) > 0

    def click_filter(self):
        els = self.driver.find_elements(*self.FILTER_BTN)
        if els: els[0].click(); self.sleep(0.5)

    def has_load_more(self):       return len(self.driver.find_elements(*self.LOAD_MORE_BTN)) > 0
