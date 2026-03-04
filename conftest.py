"""
conftest.py — imgori.com Selenium POM test suite
=================================================
• Registers html_report_plugin (step table + named screenshots in report.html)
• Provides driver fixtures
• Sets report title
"""

import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import pytest
from utilities.driver_factory import DriverFactory
from utilities.step_logger    import clear_all
from config.config            import BASE_URL

# ── Register our custom plugin ────────────────────────────────────────────────
pytest_plugins = ["utilities.html_report_plugin"]


# ── Fixtures ──────────────────────────────────────────────────────────────────

@pytest.fixture(scope="class")
def driver():
    """One browser instance shared across all tests in a class."""
    d = DriverFactory.get_driver()
    yield d
    d.quit()


@pytest.fixture(scope="function")
def fresh_driver():
    """Fresh browser for every single test function."""
    d = DriverFactory.get_driver()
    yield d
    d.quit()


# ── Session hooks ─────────────────────────────────────────────────────────────

def pytest_sessionstart(session):
    clear_all()
    os.makedirs(
        os.path.join(os.path.dirname(os.path.abspath(__file__)), "screenshots"),
        exist_ok=True,
    )


def pytest_configure(config):
    os.makedirs(
        os.path.join(os.path.dirname(os.path.abspath(__file__)), "screenshots"),
        exist_ok=True,
    )


def pytest_html_report_title(report):
    report.title = "Imgori.com — Selenium POM Automation Report"
