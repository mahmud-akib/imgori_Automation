"""
utilities/screenshot_manager.py
==========================================================
Captures a screenshot on test failure.
The filename is built as:

    <ERROR_LABEL>__<test_name>__<last_step>__<YYYYMMDD_HHMMSS>.png

ERROR_LABEL is derived from the exception class + message so the
filename immediately tells you what went wrong, e.g.:

    ASSERT_LOGO_MISSING__test_TC012__Find_logo_img_in_header__20240301_143022.png
    SELENIUM_TIMEOUT__test_TC053__Wait_for_element_present__20240301_143101.png
    ASSERT_URL_MISMATCH__test_TC001__Assert_URL_contains_imgori__20240301_143155.png
==========================================================
"""

import os
import re
from datetime import datetime

# Absolute path to screenshots/ folder (sibling of utilities/)
SCREENSHOT_DIR = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    "screenshots",
)


# ─── Internal helpers ─────────────────────────────────────────────────────────

def _ensure_dir() -> None:
    os.makedirs(SCREENSHOT_DIR, exist_ok=True)


def _timestamp() -> str:
    return datetime.now().strftime("%Y%m%d_%H%M%S")


def _sanitize(raw: str) -> str:
    """Make a string safe to use as part of a filename."""
    clean = re.sub(r"[^\w\s\-]", "_", str(raw))
    clean = re.sub(r"\s+", "_", clean).strip("_")
    return clean[:120]   # keep filenames manageable


# ─── Error label classification ───────────────────────────────────────────────

def _classify(exc: Exception) -> str:
    """
    Map an exception to a short ALL_CAPS label that becomes
    the first segment of the screenshot filename.

    Priority order:
      1. AssertionError  → inspect the assertion message
      2. Selenium exceptions  → map by class name
      3. Python built-ins     → map by class name
      4. Fallback             → UNKNOWN_<CLASSNAME>
    """
    exc_type = type(exc).__name__
    msg      = str(exc).lower()

    # ── AssertionError: read the message to pick a meaningful label ───────────
    if exc_type == "AssertionError":
        rules = [
            (["https", "http", "protocol"],                  "ASSERT_PROTOCOL_MISMATCH"),
            (["title", "brand"],                              "ASSERT_TITLE_MISMATCH"),
            (["404", "500", "error code"],                    "ASSERT_HTTP_ERROR_ON_PAGE"),
            (["url", "imgori", "navigate"],                   "ASSERT_URL_MISMATCH"),
            (["logo"],                                        "ASSERT_LOGO_MISSING"),
            (["nav", "header", "menu"],                       "ASSERT_NAV_ELEMENT_MISSING"),
            (["search", "filter"],                            "ASSERT_SEARCH_FILTER_FAILED"),
            (["image", "img", "src", "broken", "photo"],      "ASSERT_IMAGE_SRC_MISSING"),
            (["category", "categ"],                           "ASSERT_CATEGORY_MISSING"),
            (["pricing", "plan", "price"],                    "ASSERT_PRICING_ELEMENT_MISSING"),
            (["sign in", "login", "signin", "auth"],          "ASSERT_SIGNIN_FORM_MISSING"),
            (["sign up", "signup", "register"],               "ASSERT_SIGNUP_FORM_MISSING"),
            (["footer"],                                      "ASSERT_FOOTER_MISSING"),
            (["newsletter", "subscribe"],                     "ASSERT_NEWSLETTER_MISSING"),
            (["text", "content", "body"],                     "ASSERT_CONTENT_EMPTY"),
            (["scroll"],                                      "ASSERT_SCROLL_FAILED"),
            (["link", "href"],                                "ASSERT_LINK_BROKEN"),
            (["trending", "keyword", "tag"],                  "ASSERT_TRENDING_MISSING"),
            (["width", "height", "dimension"],                "ASSERT_DIMENSION_ZERO"),
            (["ready", "readystate"],                         "ASSERT_PAGE_NOT_READY"),
            (["form", "input", "field"],                      "ASSERT_FORM_ELEMENT_MISSING"),
            (["visible", "display"],                          "ASSERT_ELEMENT_NOT_VISIBLE"),
            (["count", "length", "empty"],                    "ASSERT_ELEMENT_COUNT_WRONG"),
        ]
        for keywords, label in rules:
            if any(k in msg for k in keywords):
                return label
        return "ASSERT_UNEXPECTED_FAILURE"

    # ── Selenium exceptions ───────────────────────────────────────────────────
    selenium_labels = {
        "NoSuchElementException":           "SELENIUM_ELEMENT_NOT_FOUND",
        "TimeoutException":                 "SELENIUM_TIMEOUT_WAITING_FOR_ELEMENT",
        "ElementNotInteractableException":  "SELENIUM_ELEMENT_NOT_INTERACTABLE",
        "ElementClickInterceptedException": "SELENIUM_CLICK_INTERCEPTED",
        "StaleElementReferenceException":   "SELENIUM_STALE_ELEMENT_REFERENCE",
        "InvalidSelectorException":         "SELENIUM_INVALID_CSS_SELECTOR",
        "NoSuchWindowException":            "SELENIUM_WINDOW_CLOSED",
        "SessionNotCreatedException":       "SELENIUM_SESSION_NOT_CREATED",
        "WebDriverException":               "SELENIUM_WEBDRIVER_ERROR",
    }
    for cls, label in selenium_labels.items():
        if cls in exc_type:
            return label

    # ── Python built-ins ──────────────────────────────────────────────────────
    builtin_labels = {
        "AttributeError": "PYTHON_ATTRIBUTE_ERROR",
        "ValueError":     "PYTHON_VALUE_ERROR",
        "TypeError":      "PYTHON_TYPE_ERROR",
        "IndexError":     "PYTHON_INDEX_ERROR",
        "KeyError":       "PYTHON_KEY_ERROR",
        "RuntimeError":   "PYTHON_RUNTIME_ERROR",
        "OSError":        "PYTHON_OS_ERROR",
    }
    for cls, label in builtin_labels.items():
        if cls in exc_type:
            return label

    return f"UNKNOWN_{exc_type.upper()}"


# ─── Public API ───────────────────────────────────────────────────────────────

def take_screenshot(
    driver,
    test_name: str,
    exc:       Exception = None,
    step:      str       = None,
) -> str:
    """
    Save a PNG screenshot to screenshots/ and return its absolute path.

    Filename:
        <ERROR_LABEL>__<test_name>__<last_step>__<timestamp>.png

    Returns "" if the screenshot could not be saved.
    """
    _ensure_dir()

    label     = _classify(exc) if exc else "PASS_SCREENSHOT"
    safe_name = _sanitize(test_name)
    safe_step = _sanitize(step) if step else "no_step"
    ts        = _timestamp()

    filename = f"{label}__{safe_name}__{safe_step}__{ts}.png"
    filepath = os.path.join(SCREENSHOT_DIR, filename)

    try:
        driver.save_screenshot(filepath)
        print(f"\n[Screenshot] {filename}")
    except Exception as err:
        print(f"\n[Screenshot] FAILED to save: {err}")
        return ""

    return filepath
