import pytest
from selenium import webdriver
from utils.config import Config

@pytest.fixture(scope="class")
def driver_setup(request):
    options = webdriver.ChromeOptions()
    
    # Suppress internal Chrome errors (GCM, registration errors, etc.)
    options.add_argument("--log-level=3") # Fatal errors only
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
    
    # Modern Selenium (4.6+) handles driver installation automatically
    driver = webdriver.Chrome(options=options)
    
    request.cls.driver = driver
    yield driver
    driver.quit()

@pytest.fixture
def base_url():
    return Config.BASE_URL
