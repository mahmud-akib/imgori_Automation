"""
utilities/driver_factory.py  –  Windows 11 / Python 3.14 safe WebDriver factory
"""
import os
import platform
import shutil
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from selenium.webdriver.edge.service import Service as EdgeService
from config.config import BROWSER, HEADLESS, IMPLICIT_WAIT, PAGE_LOAD_TIMEOUT, WINDOW_WIDTH, WINDOW_HEIGHT


def _chrome_options():
    o = webdriver.ChromeOptions()
    if HEADLESS:
        o.add_argument("--headless=new")
    o.add_argument("--disable-notifications")
    o.add_argument("--disable-popup-blocking")
    o.add_argument("--no-sandbox")
    o.add_argument("--disable-dev-shm-usage")
    o.add_argument("--disable-gpu")
    o.add_argument(f"--window-size={WINDOW_WIDTH},{WINDOW_HEIGHT}")
    o.add_experimental_option("excludeSwitches", ["enable-logging"])
    return o


def _get_chrome():
    options = _chrome_options()
    errors  = []

    # Strategy 1: webdriver-manager (auto-detect win64)
    try:
        from webdriver_manager.chrome import ChromeDriverManager
        path = ChromeDriverManager().install()
        if platform.machine().endswith("64") and "chromedriver-win32" in path:
            cache = os.path.join(os.environ.get("USERPROFILE", ""), ".wdm")
            shutil.rmtree(cache, ignore_errors=True)
            path = ChromeDriverManager().install()
        driver = webdriver.Chrome(service=ChromeService(path), options=options)
        print(f"[DriverFactory] Chrome via webdriver-manager: {path}")
        return driver
    except Exception as e:
        errors.append(f"S1: {e}")

    # Strategy 2: Selenium built-in
    try:
        driver = webdriver.Chrome(service=ChromeService(), options=options)
        print("[DriverFactory] Chrome via Selenium built-in")
        return driver
    except Exception as e:
        errors.append(f"S2: {e}")

    # Strategy 3: PATH
    try:
        driver = webdriver.Chrome(options=options)
        print("[DriverFactory] Chrome via PATH")
        return driver
    except Exception as e:
        errors.append(f"S3: {e}")

    raise RuntimeError(
        "\n\nChrome failed. Try: set BROWSER='edge' in config/config.py\n"
        + "\n".join(errors)
    )


def _get_edge():
    o = webdriver.EdgeOptions()
    if HEADLESS:
        o.add_argument("--headless=new")
    o.add_argument("--disable-notifications")
    o.add_argument("--disable-gpu")
    o.add_argument("--no-sandbox")
    o.add_argument(f"--window-size={WINDOW_WIDTH},{WINDOW_HEIGHT}")
    o.add_experimental_option("excludeSwitches", ["enable-logging"])
    try:
        from webdriver_manager.microsoft import EdgeChromiumDriverManager
        driver = webdriver.Edge(service=EdgeService(EdgeChromiumDriverManager().install()), options=o)
        print("[DriverFactory] Edge via webdriver-manager")
        return driver
    except Exception as e1:
        try:
            driver = webdriver.Edge(options=o)
            print("[DriverFactory] Edge via Selenium built-in")
            return driver
        except Exception as e2:
            raise RuntimeError(f"Edge failed.\nS1:{e1}\nS2:{e2}")


def _get_firefox():
    o = webdriver.FirefoxOptions()
    if HEADLESS:
        o.add_argument("--headless")
    from webdriver_manager.firefox import GeckoDriverManager
    driver = webdriver.Firefox(service=FirefoxService(GeckoDriverManager().install()), options=o)
    return driver


class DriverFactory:
    @staticmethod
    def get_driver():
        b = BROWSER.lower()
        if b == "chrome":
            d = _get_chrome()
        elif b == "edge":
            d = _get_edge()
        elif b == "firefox":
            d = _get_firefox()
        else:
            raise ValueError(f"Unknown browser '{BROWSER}'. Use chrome/edge/firefox.")
        d.implicitly_wait(IMPLICIT_WAIT)
        d.set_page_load_timeout(PAGE_LOAD_TIMEOUT)
        d.set_window_size(WINDOW_WIDTH, WINDOW_HEIGHT)
        return d
