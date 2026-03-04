"""
utilities/html_report_plugin.py
==========================================================
Bulletproof for:  pytest 8.x  |  pytest-html 4.x  |  pluggy 1.6  |  Python 3.14

ROOT CAUSE OF ORIGINAL CRASH:
    report.error   →  AttributeError ('TestReport' has no attribute 'error')
    FIXED:  use  report.outcome in ("failed", "error")

WHAT THIS PLUGIN DOES:
  1. After every test body runs, collects logged steps from step_logger.
  2. Injects a collapsible HTML step-table into the report row.
     Last step is highlighted RED on failure so you can pinpoint exactly
     which action caused the failure.
  3. On failure/error, captures a screenshot whose filename encodes the
     error type, e.g.:
       ASSERT_LOGO_MISSING__test_TC012__Find_logo_img__20240301_143022.png
     That screenshot is embedded inline (base64) in the report row.
==========================================================
"""

import os
import base64

import pytest

from utilities.screenshot_manager import take_screenshot
from utilities.step_logger import get_steps, clear_steps


# ─────────────────────────────────────────────────────────────────────────────
#  Hook  (hookwrapper=True  works on pluggy 1.6 / pytest 8.x)
# ─────────────────────────────────────────────────────────────────────────────

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """
    Intercepts report creation.
    We yield first so pytest builds the normal TestReport,
    then we attach extras to it before returning.
    """
    outcome = yield                         # let pytest build the report
    report  = outcome.get_result()          # grab the finished TestReport

    # Only act during the actual test body (not setup/teardown)
    if call.when != "call":
        return

    # ── Gather data ───────────────────────────────────────────────────────────
    driver    = _get_driver(item)
    steps     = get_steps(item.nodeid)
    clear_steps(item.nodeid)

    # SAFE outcome check — report.outcome is always "passed"/"failed"/"error"
    is_failed = report.outcome in ("failed", "error")

    # Start with whatever extras already exist (pytest-html sets this)
    extra = getattr(report, "extras", [])

    # ── 1. Step table (shown for every test) ─────────────────────────────────
    if steps:
        try:
            from pytest_html import extras as E
            extra.append(E.html(_steps_table(steps, is_failed)))
        except Exception:
            pass   # pytest-html not installed → skip silently

    # ── 2. Screenshot (failure only) ─────────────────────────────────────────
    if is_failed and driver:
        exc  = call.excinfo.value if call.excinfo else None
        path = take_screenshot(
            driver    = driver,
            test_name = item.name,
            exc       = exc,
            step      = steps[-1] if steps else None,
        )
        if path and os.path.exists(path):
            try:
                from pytest_html import extras as E
                extra.append(E.html(_screenshot_block(_b64(path), os.path.basename(path))))
            except Exception:
                pass

    report.extras = extra


# ─────────────────────────────────────────────────────────────────────────────
#  Private helpers
# ─────────────────────────────────────────────────────────────────────────────

def _get_driver(item):
    """Pull the WebDriver from the test's fixtures (either scope)."""
    for name in ("driver", "fresh_driver"):
        d = item.funcargs.get(name)
        if d:
            return d
    return None


def _b64(path: str) -> str:
    with open(path, "rb") as fh:
        return base64.b64encode(fh.read()).decode("utf-8")


def _steps_table(steps: list, failed: bool) -> str:
    """
    Build a collapsible HTML <details> block with a step-by-step table.
    On failure the LAST row is highlighted red — that is the failing step.
    """
    rows = ""
    total = len(steps)

    for idx, text in enumerate(steps, 1):
        is_last = (idx == total)

        if failed and is_last:
            row_bg    = "#ffe6e6"
            row_color = "#b00020"
            row_fw    = "bold"
            badge     = "&#10060;&nbsp;FAILED&nbsp;STEP"
        else:
            row_bg    = "#f5f9ff"
            row_color = "#1a2e50"
            row_fw    = "normal"
            badge     = f"Step&nbsp;{idx}"

        rows += (
            f'<tr style="background:{row_bg};color:{row_color};font-weight:{row_fw};'
            f'border-bottom:1px solid #d0d8e8;">'
            f'<td style="padding:5px 14px;width:150px;font-size:11px;'
            f'white-space:nowrap;border-right:1px solid #d0d8e8;">{badge}</td>'
            f'<td style="padding:5px 14px;font-size:12px;">{text}</td>'
            f'</tr>\n'
        )

    hdr_color = "#b00020" if failed else "#1a2e50"

    return (
        f'<details open style="margin:6px 0;font-family:Arial,sans-serif;">'
        f'<summary style="font-weight:bold;font-size:13px;cursor:pointer;'
        f'color:{hdr_color};padding:3px 0;">'
        f'&#128203;&nbsp;Test Steps &mdash; {total} executed</summary>'
        f'<table style="width:100%;border-collapse:collapse;'
        f'margin-top:5px;border:1px solid #c8d4e8;">'
        f'{rows}'
        f'</table>'
        f'</details>'
    )


def _screenshot_block(img_b64: str, filename: str) -> str:
    """
    Build a collapsible HTML <details> block that shows:
      • The error label extracted from the filename (e.g. ASSERT_LOGO_MISSING)
      • The full filename
      • The embedded screenshot image
    """
    # Filename format: ERROR_LABEL__test_name__last_step__timestamp.png
    error_label = filename.split("__")[0] if "__" in filename else filename

    return (
        f'<details open style="margin:6px 0;font-family:Arial,sans-serif;">'
        f'<summary style="font-weight:bold;font-size:13px;cursor:pointer;'
        f'color:#b00020;padding:3px 0;">'
        f'&#128247;&nbsp;Screenshot &mdash; '
        f'<span style="background:#ffeaea;padding:2px 8px;border-radius:3px;'
        f'font-family:monospace;font-size:12px;color:#b00020;">'
        f'{error_label}</span></summary>'
        f'<div style="margin-top:6px;">'
        f'<p style="font-size:11px;color:#555;margin:0 0 4px;">'
        f'<b>File:</b>&nbsp;{filename}</p>'
        f'<img src="data:image/png;base64,{img_b64}" '
        f'alt="{error_label}" '
        f'style="max-width:100%;border:2px solid #b00020;'
        f'border-radius:4px;display:block;"/>'
        f'</div>'
        f'</details>'
    )
