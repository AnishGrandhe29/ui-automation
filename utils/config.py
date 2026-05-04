import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    # Default Environment
    ENV = os.getenv("TEST_ENV", "dev").lower()
    
    # URL Mapping
    URLS = {
        "dev": "https://apps-dev.callmeooo.com/callmeooo/4healths",
        "staging": "https://apps-staging.callmeooo.com/callmeooo/4healths",
        "prod": "https://apps.callmeooo.com/callmeooo/4healths"
    }
    
    BASE_URL = URLS.get(ENV, URLS["dev"])
    TEST_USER = os.getenv("TEST_USER")
    TEST_PASSWORD = os.getenv("TEST_PASSWORD")
    BROWSER = os.getenv("BROWSER", "chrome")
    HEADLESS = os.getenv("HEADLESS", "false").lower() == "true"
