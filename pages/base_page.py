"""
pages/base_page.py
==========================================================
Parent Page Object — every public method logs a step.

The step text goes to step_logger under the current pytest
test node id (read from PYTEST_CURRENT_TEST env var).

html_report_plugin reads these steps and renders them as a
numbered table in report.html. The last step before a failure
is highlighted RED so you can see exactly where it broke.
==========================================================
"""

import os, time
from selenium.webdriver.support.ui      import WebDriverWait
from selenium.webdriver.support         import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys     import Keys
from selenium.common.exceptions         import TimeoutException, NoSuchElementException
from config.config                      import EXPLICIT_WAIT, BASE_URL
from utilities.step_logger              import log_step


class BasePage:

    def __init__(self, driver):
        self.driver  = driver
        self.wait    = WebDriverWait(driver, EXPLICIT_WAIT)
        self.actions = ActionChains(driver)

    # ── Step logger ───────────────────────────────────────────────────────────

    def _step(self, msg: str) -> None:
        tid = os.environ.get("PYTEST_CURRENT_TEST", "unknown_test").split(" ")[0]
        log_step(tid, msg)

    # ── Navigation ────────────────────────────────────────────────────────────

    def open(self, path: str = "/") -> None:
        self._step(f"Navigate to: {BASE_URL}{path}")
        self.driver.get(BASE_URL + path)

    def get_current_url(self) -> str:
        url = self.driver.current_url
        self._step(f"Current URL → {url}")
        return url

    def get_title(self) -> str:
        t = self.driver.title
        self._step(f"Page title → '{t}'")
        return t

    def refresh(self) -> None:
        self._step("Refresh page")
        self.driver.refresh()

    def go_back(self) -> None:
        self._step("Browser ← Back")
        self.driver.back()

    def go_forward(self) -> None:
        self._step("Browser → Forward")
        self.driver.forward()

    # ── Waits ─────────────────────────────────────────────────────────────────

    def wait_for_element(self, locator):
        self._step(f"Wait PRESENT: {locator[1]}")
        return self.wait.until(EC.presence_of_element_located(locator))

    def wait_for_visible(self, locator):
        self._step(f"Wait VISIBLE: {locator[1]}")
        return self.wait.until(EC.visibility_of_element_located(locator))

    def wait_for_clickable(self, locator):
        self._step(f"Wait CLICKABLE: {locator[1]}")
        return self.wait.until(EC.element_to_be_clickable(locator))

    def is_element_present(self, locator) -> bool:
        try:
            self.wait_for_element(locator)
            self._step(f"FOUND: {locator[1]}")
            return True
        except (TimeoutException, NoSuchElementException):
            self._step(f"NOT FOUND: {locator[1]}")
            return False

    def is_element_visible(self, locator) -> bool:
        try:
            self.wait_for_visible(locator)
            self._step(f"VISIBLE: {locator[1]}")
            return True
        except (TimeoutException, NoSuchElementException):
            self._step(f"NOT VISIBLE: {locator[1]}")
            return False

    # ── Element actions ───────────────────────────────────────────────────────

    def click(self, locator) -> None:
        self._step(f"Click: {locator[1]}")
        self.wait_for_clickable(locator).click()

    def type_text(self, locator, text: str) -> None:
        self._step(f"Type '{text}' → {locator[1]}")
        el = self.wait_for_visible(locator)
        el.clear(); el.send_keys(text)

    def get_text(self, locator) -> str:
        t = self.wait_for_visible(locator).text
        self._step(f"Read text: '{t[:60]}'")
        return t

    def get_attribute(self, locator, attr: str) -> str:
        v = self.wait_for_element(locator).get_attribute(attr)
        self._step(f"Attribute '{attr}' = '{v}'")
        return v

    def hover(self, locator) -> None:
        self._step(f"Hover: {locator[1]}")
        self.actions.move_to_element(self.wait_for_visible(locator)).perform()

    # ── Scroll ────────────────────────────────────────────────────────────────

    def scroll_to_bottom(self) -> None:
        self._step("JS scroll → bottom of page")
        self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")

    def scroll_to_top(self) -> None:
        self._step("JS scroll → top of page (0,0)")
        self.driver.execute_script("window.scrollTo(0, 0);")

    def scroll_by(self, y: int = 400) -> None:
        self._step(f"JS scrollBy(0, {y})")
        self.driver.execute_script(f"window.scrollBy(0, {y});")

    def scroll_to_element(self, locator) -> None:
        self._step(f"Scroll to element: {locator[1]}")
        el = self.wait_for_element(locator)
        self.driver.execute_script("arguments[0].scrollIntoView(true);", el)

    # ── Page state ────────────────────────────────────────────────────────────

    def get_page_source(self) -> str:
        self._step("Read page HTML source")
        return self.driver.page_source

    def get_body_text(self) -> str:
        from selenium.webdriver.common.by import By
        t = self.driver.find_element(By.TAG_NAME, "body").text
        self._step(f"Body text (first 80 chars): '{t[:80]}'")
        return t

    def is_page_ready(self) -> bool:
        s = self.driver.execute_script("return document.readyState")
        self._step(f"document.readyState = '{s}'")
        return s == "complete"

    def get_scroll_y(self) -> int:
        y = self.driver.execute_script("return window.scrollY")
        self._step(f"window.scrollY = {y}px")
        return y

    def set_window_size(self, w: int, h: int) -> None:
        self._step(f"Set window → {w}x{h}")
        self.driver.set_window_size(w, h)

    def get_all_links(self) -> list:
        from selenium.webdriver.common.by import By
        items = self.driver.find_elements(By.TAG_NAME, "a")
        self._step(f"Found {len(items)} <a> elements")
        return items

    def get_all_images(self) -> list:
        from selenium.webdriver.common.by import By
        items = self.driver.find_elements(By.TAG_NAME, "img")
        self._step(f"Found {len(items)} <img> elements")
        return items

    def get_all_inputs(self) -> list:
        from selenium.webdriver.common.by import By
        items = self.driver.find_elements(By.TAG_NAME, "input")
        self._step(f"Found {len(items)} <input> elements")
        return items

    def sleep(self, seconds: float = 1) -> None:
        self._step(f"Sleep {seconds}s")
        time.sleep(seconds)
