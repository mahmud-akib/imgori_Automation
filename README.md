# Imgori.com – Selenium POM Test Suite
### 100 Test Cases | Page Object Model | Named Screenshots | Step-by-Step HTML Report

---

## Project Structure

```
imgori_pom/
│
├── config/
│   └── config.py                   ← BASE_URL, credentials, page URLs, timeouts
│
├── pages/                          ← Page Object classes
│   ├── base_page.py                ← Parent: Selenium helpers + step logging
│   ├── home_page.py                ← Homepage POM
│   ├── navbar_page.py              ← Navbar/Header POM
│   ├── signin_page.py              ← Sign-In page POM
│   ├── signup_page.py              ← Sign-Up page POM
│   ├── categories_page.py          ← Categories page POM
│   ├── pricing_page.py             ← Pricing page POM
│   ├── browse_page.py              ← Browse/Gallery page POM
│   └── footer_page.py              ← Footer & Newsletter POM
│
├── utilities/
│   ├── driver_factory.py           ← Windows 11 safe Chrome/Edge/Firefox setup
│   ├── screenshot_manager.py       ← Error-named screenshots on failure
│   ├── step_logger.py              ← Per-test step tracker
│   └── html_report_plugin.py       ← Embeds steps + screenshot into report.html
│
├── tests/                          ← 10 test files, 100 test cases
│   ├── test_01_page_load.py        ← TC001–TC010: Page load & navigation
│   ├── test_02_navbar.py           ← TC011–TC020: Header & navbar
│   ├── test_03_homepage_content.py ← TC021–TC035: Homepage content
│   ├── test_04_search_filter.py    ← TC036–TC050: Search & filter
│   ├── test_05_signin.py           ← TC051–TC060: Sign-in page
│   ├── test_06_signup.py           ← TC061–TC070: Sign-up page
│   ├── test_07_categories_pricing.py ← TC071–TC080: Categories & Pricing
│   ├── test_08_footer.py           ← TC081–TC090: Footer & Newsletter
│   ├── test_09_responsive.py       ← TC091–TC095: Responsive viewports
│   └── test_10_multipage.py        ← TC096–TC100: Multi-page & final checks
│
├── screenshots/                    ← Auto-created, named failure screenshots
├── conftest.py                     ← Fixtures + plugin registration
├── pytest.ini                      ← Auto-generates report.html
└── requirements.txt
```

---

## Setup in PyCharm

### Step 1 – Install dependencies
```powershell
pip install -r requirements.txt
```

### Step 2 – Run all 100 tests
```powershell
pytest
```
Opens Chrome, runs all 100 TCs, and generates **report.html**.

### Step 3 – Open the report
Double-click `report.html` in the project root, or right-click → Open In → Browser.

---

## Screenshot Naming

On failure, screenshots are saved as:
```
ASSERT_LOGO_MISSING__test_TC012__Find_logo_img_in_header__20240301_143022.png
SELENIUM_TIMEOUT__test_TC053__Find_input_email__20240301_143055.png
ASSERT_URL_MISMATCH__test_TC001__Assert_URL_contains_imgori__20240301_143101.png
```

---

## Configuration

Edit `config/config.py`:

| Setting | Default | Description |
|---------|---------|-------------|
| BASE_URL | http://www.imgori.com | Target site |
| BROWSER | chrome | chrome / edge / firefox |
| HEADLESS | False | True for CI/CD |
| IMPLICIT_WAIT | 10s | Default element wait |
| EXPLICIT_WAIT | 15s | WebDriverWait timeout |

**Windows 11 tip:** If Chrome fails, set `BROWSER = "edge"` — Edge is pre-installed.

---

## Run Specific Tests

```powershell
# One group
pytest tests/test_05_signin.py -v

# One test case
pytest tests/test_05_signin.py::TestSignIn::test_TC053_email_input_present -v

# With HTML report
pytest --html=report.html --self-contained-html
```
