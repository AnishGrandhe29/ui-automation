import pytest
from selenium import webdriver
from utils.config import Config

@pytest.fixture(scope="class")
def driver_setup(request):
    options = webdriver.ChromeOptions()
    options.add_argument("--disable-features=BackForwardCache")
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
