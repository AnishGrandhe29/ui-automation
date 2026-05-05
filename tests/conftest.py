import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from utils.config import Config
from pages.login_page import LoginPage


def _build_chrome_options():
    """Shared Chrome options builder."""
    options = webdriver.ChromeOptions()
    options.add_argument("--log-level=3")
    options.add_argument("--silent")
    options.add_argument("--disable-gcm")
    options.add_argument("--disable-features=BackForwardCache")
    options.add_argument("--disable-background-networking")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--start-maximized")
    if Config.HEADLESS:
        options.add_argument("--headless")
        options.add_argument("--window-size=1920,1080")
    return options


# ─────────────────────────────────────────────────────────────
# SESSION driver — logged in ONCE, shared by profile / MH tests
# ─────────────────────────────────────────────────────────────
@pytest.fixture(scope="session")
def logged_in_driver():
    """
    Launches Chrome, logs in ONCE, and yields the authenticated driver
    to every test that requests it via driver_setup.
    Browser is closed only after the entire session finishes.
    """
    driver = webdriver.Chrome(options=_build_chrome_options())
    driver.get(Config.BASE_URL)
    LoginPage(driver).login(Config.TEST_USER, Config.TEST_PASSWORD)
    WebDriverWait(driver, 30).until(
        lambda d: "4healths" in d.current_url
    )
    yield driver
    driver.quit()


@pytest.fixture(scope="class")
def driver_setup(request, logged_in_driver):
    """
    Injects the shared authenticated driver into each test class (self.driver).
    Used by profile, MH, and other tests that need an already-logged-in session.
    """
    request.cls.driver = logged_in_driver
    yield logged_in_driver


# ─────────────────────────────────────────────────────────────
# FRESH driver — clean browser for login / registration tests
# ─────────────────────────────────────────────────────────────
@pytest.fixture(scope="class")
def fresh_driver_setup(request):
    """
    Starts a BRAND NEW browser (not logged in).
    Used by test_login.py and test_registration.py which need to see
    the landing page with the Login / Register buttons visible.
    Browser is quit after the class finishes.
    """
    driver = webdriver.Chrome(options=_build_chrome_options())
    request.cls.driver = driver
    yield driver
    driver.quit()


@pytest.fixture
def base_url():
    return Config.BASE_URL
