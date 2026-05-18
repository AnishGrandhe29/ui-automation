# -*- coding: utf-8 -*-
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import Select
from selenium.common.exceptions import NoSuchElementException
from selenium.common.exceptions import NoAlertPresentException
import unittest, time, re

class AppDynamicsJob15(unittest.TestCase):
    def setUp(self):
        # AppDynamics will automatically override this web driver
        # as documented in https://docs.appdynamics.com/display/PRO44/Write+Your+First+Script
        self.driver = webdriver.Firefox()
        self.driver.implicitly_wait(30)
        self.base_url = "https://www.google.com/"
        self.verificationErrors = []
        self.accept_next_alert = True
    
    def test_app_dynamics_job(self):
        driver = self.driver
        driver.get("https://apps-dev.callmeooo.com/callmeooo/4healths")
        driver.find_element_by_id("lp-login-button").click()
        driver.get("https://auth-dev.callmeooo.com/auth/realms/4healths/protocol/openid-connect/auth?client_id=trovity-frontend&redirect_uri=https%3A%2F%2Fapps-dev.callmeooo.com%2Fcallmeooo%2F4healths&state=cb4d3b7d-f122-4e48-ae8a-8d8ebef1707e&response_mode=fragment&response_type=code&scope=openid&nonce=3da6217d-44fc-4f16-ae9a-1947b3dcd947&code_challenge=hpaCzoUI9I8dqXL_L9Uzv48lTEucgBMyZg29svIs488&code_challenge_method=S256")
        driver.find_element_by_id("username").clear()
        driver.find_element_by_id("username").send_keys("919573464433")
        driver.find_element_by_id("password").click()
        driver.find_element_by_id("password").clear()
        driver.find_element_by_id("password").send_keys("Anuj@123")
        driver.find_element_by_id("kc-login").click()
        driver.get("https://apps-dev.callmeooo.com/callmeooo/4healths#state=cb4d3b7d-f122-4e48-ae8a-8d8ebef1707e&session_state=236d1ecc-e41d-4b0e-8f50-9eaacd5d71f1&iss=https%3A%2F%2Fauth-dev.callmeooo.com%2Fauth%2Frealms%2F4healths&code=9f7b0315-b47d-4efa-a163-6b37ded2a567.236d1ecc-e41d-4b0e-8f50-9eaacd5d71f1.b9542bff-f01d-44e2-a34d-815888d87969")
        driver.get("https://apps-dev.callmeooo.com/callmeooo/home")
        driver.find_element_by_xpath("//div[@id='root']/div/div/div/main/section/div/div/div/div/div/div[4]/div[4]/div/div[2]/div[2]/p").click()
        driver.find_element_by_xpath("//input[@value='']").click()
        driver.find_element_by_xpath("//input[@value='']").click()
        driver.find_element_by_xpath("//input[@value='']").click()
        driver.find_element_by_xpath("//input[@value='Anuj@123']").clear()
        driver.find_element_by_xpath("//input[@value='Anuj@123']").send_keys("Anuj@123")
        driver.find_element_by_xpath("//div[@id='root']/div/div/div/main/section/div/div/section/div[2]/div/button").click()
    
    def is_element_present(self, how, what):
        try: self.driver.find_element(by=how, value=what)
        except NoSuchElementException as e: return False
        return True
    
    def is_alert_present(self):
        try: self.driver.switch_to_alert()
        except NoAlertPresentException as e: return False
        return True
    
    def close_alert_and_get_its_text(self):
        try:
            alert = self.driver.switch_to_alert()
            alert_text = alert.text
            if self.accept_next_alert:
                alert.accept()
            else:
                alert.dismiss()
            return alert_text
        finally: self.accept_next_alert = True
    
    def tearDown(self):
        # To know more about the difference between verify and assert,
        # visit https://www.seleniumhq.org/docs/06_test_design_considerations.jsp#validating-results
        self.assertEqual([], self.verificationErrors)

if __name__ == "__main__":
    unittest.main()
