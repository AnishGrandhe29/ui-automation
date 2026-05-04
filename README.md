# 4Healths UI Automation

Modular E2E testing framework using Pytest, Selenium, and Allure.

## Directory Structure

- **`pages/`**: Contains Page Object Model (POM) classes. Each file represents a logical page or component in the application.
  - `base_page.py`: Common Selenium interactions (wait, click, scroll).
  - `landing_page.py`: Landing screen buttons (Login/Register).
  - `login_page.py`: Authentication via Keycloak.
  - `registration_page.py`: User registration form.
  - `profile_page.py`: Profile updates, Preferences, and Logout.
  - `dashboard_page.py`: Post-login navigation and visibility.
  - `chatbot_page.py`: Chatbot interaction and message verification.
- **`tests/`**: Contains the actual test scenarios, split by feature.
  - `conftest.py`: Shared fixtures for WebDriver initialization.
  - `test_auth.py`: Registration, Login, and Logout flows.
  - `test_profile.py`: Profile details and User preferences.
  - `test_chatbot.py`: Chatbot interaction tests.
- **`utils/`**: Helper modules and utility functions.
  - `data_generator.py`: Stateful generation of unique test data (emails/phones).
- **`data/`**: Storage for test data and state files.
- **`assets/`**: Static assets like CSS for custom Allure reporting.
- **`archive/`**: Old monolithic scripts (kept as backup).

## Running Tests

To run all tests:
```bash
pytest
```

To run a specific feature:
```bash
pytest tests/test_auth.py
```

## Reporting

Test results are automatically saved to `allure-results`. To view the report:
```bash
allure serve allure-results
```