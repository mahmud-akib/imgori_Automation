"""
config/config.py  –  imgori.com test suite configuration
"""

BASE_URL = "http://www.imgori.com"

# Browser: "chrome" | "edge" | "firefox"
BROWSER  = "chrome"
HEADLESS = False

IMPLICIT_WAIT    = 10   # seconds
EXPLICIT_WAIT    = 15   # seconds
PAGE_LOAD_TIMEOUT = 30  # seconds

WINDOW_WIDTH  = 1920
WINDOW_HEIGHT = 1080

# Test credentials (update with real ones to test auth flows)
VALID_EMAIL    = "testuser@example.com"
VALID_PASSWORD = "Test@1234"
INVALID_EMAIL  = "notanemail"
INVALID_PASSWORD = "wrongpass"

# Newsletter
TEST_EMAIL_NEWSLETTER = "newsletter@test.com"

# Site pages (relative paths)
URLS = {
    "home":        "/",
    "sign_in":     "/sign-in",
    "sign_up":     "/sign-up",
    "categories":  "/categories",
    "pricing":     "/pricing",
    "browse":      "/browse",
    "license":     "/license",
    "support":     "/support",
    "contributor": "/contributor",
    "terms":       "/terms-conditions",
    "privacy":     "/privacy-policy",
    "refund":      "/refund-policy",
    "faq":         "/faq",
    "download":    "/user-download",
}

# Category sub-pages
CATEGORY_URLS = {
    "lifestyle":    "/categories/lifestyle-people",
    "nature":       "/categories/nature-travel",
    "food":         "/categories/food-culinary",
    "seasonal":     "/categories/seasonal-holiday-image",
    "technology":   "/categories/technology",
    "interior":     "/categories/interior-design",
    "family":       "/categories/family",
    "sports":       "/categories/sports",
    "adventure":    "/categories/adventure",
    "education":    "/categories/education",
}

# Trending keywords visible on homepage
TRENDING_KEYWORDS = ["Nature", "Business", "Travel", "Health", "Technology", "Food", "People", "Sports"]
