"""TC091-095  –  Responsive Viewports | Page Object: HomePage"""
import os, pytest
from pages.home_page import HomePage
from utilities.step_logger import log_step

def step(m):
    tid = os.environ.get("PYTEST_CURRENT_TEST","unknown").split(" ")[0]; log_step(tid, m)

@pytest.mark.usefixtures("driver")
class TestResponsive:

    def test_TC091_full_hd_1920x1080(self, driver):
        """TC091: Homepage should render correctly at 1920x1080 (Full HD)."""
        step("Set browser window size to 1920x1080 (Full HD desktop)")
        p = HomePage(driver); p.set_window_size(1920, 1080)
        step("Navigate to imgori homepage at desktop resolution")
        p.load()
        step("Verify <body> element is visible at this viewport")
        result = p.is_body_visible()
        step(f"Assert body visible  [got: {result}]"); assert result

    def test_TC092_laptop_1366x768(self, driver):
        """TC092: Homepage should render correctly at 1366x768 (laptop)."""
        step("Set browser window size to 1366x768 (standard laptop)")
        p = HomePage(driver); p.set_window_size(1366, 768)
        step("Navigate to imgori homepage at laptop resolution")
        p.load()
        step("Execute JS: document.readyState at laptop viewport")
        ready = p.is_page_ready()
        step(f"Assert readyState == 'complete'  [got: {ready}]"); assert ready

    def test_TC093_tablet_768x1024(self, driver):
        """TC093: Homepage should render correctly at 768x1024 (iPad portrait)."""
        step("Set browser window size to 768x1024 (iPad portrait)")
        p = HomePage(driver); p.set_window_size(768, 1024)
        step("Navigate to imgori homepage at tablet resolution")
        p.load()
        step("Verify <body> element is visible on tablet viewport")
        result = p.is_body_visible()
        step(f"Assert body visible  [got: {result}]"); assert result

    def test_TC094_mobile_375x812(self, driver):
        """TC094: Homepage should render correctly at 375x812 (iPhone X)."""
        step("Set browser window size to 375x812 (iPhone X mobile)")
        p = HomePage(driver); p.set_window_size(375, 812)
        step("Navigate to imgori homepage at mobile resolution")
        p.load()
        step("Read visible body text on mobile viewport")
        text = p.get_body_text()
        step(f"Assert body text is not empty  [got: {len(text)} chars]")
        assert len(text.strip()) > 0
        step("Restore window size to 1920x1080")
        p.set_window_size(1920, 1080)

    def test_TC095_body_width_positive_after_resize(self, driver):
        """TC095: document.body.offsetWidth should remain positive after resize."""
        step("Set browser window size to 768x1024 (tablet)")
        p = HomePage(driver); p.set_window_size(768, 1024)
        step("Navigate to imgori homepage")
        p.load()
        step("Execute JS: return document.body.offsetWidth")
        w = p.get_body_width()
        step(f"Assert body width > 0  [got: {w}px]")
        assert w > 0
        step("Restore window size to 1920x1080")
        p.set_window_size(1920, 1080)
