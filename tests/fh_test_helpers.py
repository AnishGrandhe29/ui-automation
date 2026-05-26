import time

from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


def wait_for(driver, timeout=20):
    return WebDriverWait(driver, timeout)


def js_click(driver, element):
    driver.execute_script(
        "arguments[0].scrollIntoView({behavior: 'smooth', block: 'center'});",
        element,
    )
    driver.execute_script("arguments[0].click();", element)


def reliable_click(driver, element):
    try:
        ActionChains(driver).move_to_element(element).pause(0.2).click().perform()
    except Exception:
        js_click(driver, element)


def first_visible(driver, locators, timeout=15):
    wait = wait_for(driver, timeout)
    last_error = None
    for by, value in locators:
        try:
            elements = wait.until(EC.presence_of_all_elements_located((by, value)))
            for element in elements:
                if element.is_displayed():
                    return element
        except Exception as exc:
            last_error = exc
    if last_error:
        raise last_error
    raise AssertionError("No visible element found for provided locators")


def click_first_visible(driver, locators, timeout=15):
    element = first_visible(driver, locators, timeout)
    reliable_click(driver, element)
    return element


def enter_financial_health(driver, base_url):
    if "financialhealth" in driver.current_url.lower():
        return

    try:
        click_first_visible(
            driver,
            [
                (By.ID, "header-tab-financial-health"),
                (
                    By.XPATH,
                    "//h3[contains(., 'Financial Health')] | "
                    "//p[contains(., 'Your Risk, Managed Right')] | "
                    "//*[normalize-space(.)='Financial Health']",
                ),
            ],
            timeout=8,
        )
        wait_for(driver, 10).until(EC.url_contains("financialhealth"))
    except Exception:
        driver.get(f"{base_url}/financialhealth")
        wait_for(driver, 10).until(EC.url_contains("financialhealth"))


def open_my_policies(driver, base_url):
    enter_financial_health(driver, base_url)
    try:
        click_first_visible(
            driver,
            [
                (By.ID, "sidebar-nav-my-policies"),
                (
                    By.XPATH,
                    "//a[contains(., 'My Policies')] | "
                    "//button[contains(., 'My Policies')] | "
                    "//*[normalize-space(.)='My Policies']",
                ),
            ],
            timeout=8,
        )
        wait_for(driver, 10).until(EC.url_contains("my-policies"))
    except Exception:
        driver.get(f"{base_url}/financialhealth/my-policies")
        wait_for(driver, 10).until(EC.url_contains("my-policies"))


def open_first_policy_details(driver, base_url):
    open_my_policies(driver, base_url)
    return click_first_visible(
        driver,
        [
            (By.ID, "policy-view-details-0"),
            (
                By.XPATH,
                "(//button[contains(., 'View Details') or contains(., 'Details')])[1]",
            ),
            (
                By.XPATH,
                "(//*[contains(., 'View Details') and (self::button or @role='button')])[1]",
            ),
        ],
        timeout=25,
    )


def open_policy_tab(driver, tab_name):
    click_first_visible(
        driver,
        [
            (
                By.XPATH,
                f"//button[.//span[normalize-space()='{tab_name}'] or normalize-space()='{tab_name}']",
            ),
            (By.XPATH, f"//*[normalize-space()='{tab_name}']"),
        ],
        timeout=20,
    )


def open_endorsement_request(driver):
    print("Clicking visible 'REQUEST CHANGES' button...")
    request_button = click_first_visible(
        driver,
        [
            (
                By.XPATH,
                "//button[contains(translate(normalize-space(.), "
                "'abcdefghijklmnopqrstuvwxyz', 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'), 'REQUEST CHANGES')]",
            ),
            (
                By.XPATH,
                "//*[self::button or @role='button'][contains(translate(normalize-space(.), "
                "'abcdefghijklmnopqrstuvwxyz', 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'), 'REQUEST CHANGES')]",
            ),
        ],
        timeout=20,
    )
    try:
        wait_for(driver, 10).until(
            EC.presence_of_element_located(
                (
                    By.XPATH,
                    "//div[@role='dialog' and (contains(., 'Raise a Request') "
                    "or contains(., 'Policy Corrections') or contains(., 'Asset Details'))]",
                )
            )
        )
    except Exception:
        # Some builds animate the first-step choices without role=dialog immediately.
        reliable_click(driver, request_button)
        wait_for(driver, 10).until(
            EC.presence_of_element_located(
                (
                    By.XPATH,
                    "//div[contains(., 'Raise a Request') "
                    "or contains(., 'Policy Corrections') or contains(., 'Asset Details')]",
                )
            )
        )


def choose_endorsement_type(driver, preferred_text):
    print(f"Selecting endorsement request type: {preferred_text}")
    dialog_scope = "//div[@role='dialog']"
    option_xpath = (
        f"{dialog_scope}//*[contains(normalize-space(.), '{preferred_text}') "
        "and (self::button or @role='button' or contains(@class, 'cursor-pointer') "
        "or contains(@class, 'rounded') or contains(@class, 'border'))]"
    )
    try:
        click_first_visible(driver, [(By.XPATH, option_xpath)], timeout=8)
    except Exception:
        click_first_visible(
            driver,
            [
                (
                    By.XPATH,
                    f"({dialog_scope}//*[self::button or @role='button' "
                    "or contains(@class, 'cursor-pointer') or contains(@class, 'hover:bg-') "
                    "or contains(@class, 'border')][not(contains(., 'Go Back')) "
                    "and not(contains(., 'Submit')) and not(contains(@class, 'right-3'))])[1]",
                )
            ],
            timeout=10,
        )
    wait_for(driver, 10).until(
        EC.presence_of_element_located(
            (
                By.XPATH,
                "//div[@role='dialog']//input[@name='newValue'] | "
                "//div[@role='dialog']//*[contains(., 'New Value')] | "
                "//div[@role='dialog']//input[@name='existingError'] | "
                "//div[@role='dialog']//textarea",
            )
        )
    )


def select_first_dropdown_option(driver):
    try:
        dropdown = first_visible(
            driver,
            [
                (
                    By.XPATH,
                    "//label[contains(., 'Policy Details')]/following::button[contains(., 'Select an option')][1]",
                ),
                (By.XPATH, "//button[contains(., 'Select an option')]"),
            ],
            timeout=5,
        )
        reliable_click(driver, dropdown)
        click_first_visible(
            driver,
            [
                (By.XPATH, "//*[(@role='option' or @role='menuitem') and normalize-space()]"),
                (
                    By.XPATH,
                    "//div[@data-radix-popper-content-wrapper]//*[normalize-space() "
                    "and not(self::svg) and not(self::path)]",
                ),
            ],
            timeout=10,
        )
    except Exception as exc:
        raise AssertionError(f"Could not select required policy details dropdown option: {exc}") from exc


def fill_endorsement_form(driver, new_value):
    select_first_dropdown_option(driver)

    try:
        new_value_input = first_visible(
            driver,
            [
                (By.NAME, "newValue"),
                (
                    By.XPATH,
                    "//label[contains(., 'New Value')]/following::input[not(@disabled)][1]",
                ),
                (
                    By.XPATH,
                    "//div[@role='dialog']//input[not(@disabled) and not(contains(@class, 'opacity-0'))][last()]",
                ),
            ],
            timeout=10,
        )
        new_value_input.clear()
        new_value_input.send_keys(new_value)
    except Exception:
        existing_error_input = first_visible(
            driver,
            [
                (By.NAME, "existingError"),
                (
                    By.XPATH,
                    "//label[contains(., 'Existing') or contains(., 'Error')]/following::textarea[1] | "
                    "//label[contains(., 'Existing') or contains(., 'Error')]/following::input[1]",
                ),
            ],
            timeout=10,
        )
        existing_error_input.clear()
        existing_error_input.send_keys("Name is not correct")

        mod_required_input = first_visible(
            driver,
            [
                (By.NAME, "modificationRequired"),
                (
                    By.XPATH,
                    "//label[contains(., 'Modification') or contains(., 'Required')]/following::textarea[1] | "
                    "//label[contains(., 'Modification') or contains(., 'Required')]/following::input[1]",
                ),
            ],
            timeout=10,
        )
        mod_required_input.clear()
        mod_required_input.send_keys(new_value)

    submit_btn = first_visible(
        driver,
        [
            (By.XPATH, "//div[@role='dialog']//button[contains(., 'Submit')]"),
            (
                By.XPATH,
                "//button[@type='submit' or contains(., 'Submit') or contains(., 'Request')]",
            ),
        ],
        timeout=10,
    )
    js_click(driver, submit_btn)

