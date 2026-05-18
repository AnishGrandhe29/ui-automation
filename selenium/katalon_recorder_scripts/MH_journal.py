# -*- coding: utf-8 -*-
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import Select
from selenium.common.exceptions import NoSuchElementException
from selenium.common.exceptions import NoAlertPresentException
import unittest, time, re

class AppDynamicsJob13(unittest.TestCase):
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
        driver.find_element_by_xpath("//div[@id='root']/div/div/div/main/section/div/div/div/div/div/div[4]/div[2]/div/div[2]/div[2]/p").click()
        driver.find_element_by_xpath("//div[@id='root']/div/div/div/main/section/div/div/div[2]/div[3]/div[2]/div/div/div/button/span").click()
        driver.find_element_by_xpath("//div[@id='root']/div/div/div/main/section/div/div/div[3]/div/div[2]/div/div/div/button").click()
        driver.find_element_by_xpath("//div[@id='root']/div/div/div/main/section/div/div/div[3]/div/div[2]/div/div/div[2]/button[2]").click()
        driver.find_element_by_xpath("//div[@id='root']/div/div/div/main/section/div/div/div[3]/div/div[2]/div/div/div[2]/button[2]").click()
        driver.find_element_by_xpath("//div[@id='root']/div/div/div/main/section/div/div/div[3]/div/div[2]/div/div/div[2]/button[2]").click()
        driver.find_element_by_xpath("//div[@id='root']/div/div/div/main/section/div/div/div[3]/div/div[2]/div/div/div[2]/button[2]").click()
        driver.find_element_by_xpath("//div[@id='root']/div/div/div/main/section/div/div/div[3]/div/div[2]/div/div/div[2]/button[2]").click()
        driver.find_element_by_xpath("//div[@id='root']/div/div/div/main/section/div/div/div[3]/div/div[2]/div/div/div[2]/button[2]").click()
        driver.find_element_by_xpath("//div[@id='root']/div/div/div/main/section/div/div/div[3]/div/div[2]/div/div/div[2]/button[2]").click()
        driver.find_element_by_xpath("//div[@id='root']/div/div/div/main/section/div/div/div[3]/div/div[2]/div/div/div[2]/button[2]").click()
        driver.find_element_by_xpath("//div[@id='root']/div/div/div/main/section/div/div/div[3]/div/div[2]/div/div/div[2]/button[2]").click()
        driver.find_element_by_xpath("//div[@id='root']/div/div/div/main/section/div/div/div[3]/div/div[2]/div/div/div[2]/button[2]").click()
        driver.find_element_by_xpath("//div[@id='root']/div/div/div/main/section/div/div/div[3]/div/div/div/button/span").click()
        driver.find_element_by_xpath("//div[@id='root']/div/div/div/main/section/div/div/div[2]/div[3]/div/div[2]/div[2]/div/button").click()
        driver.find_element_by_xpath("//div/div/div/button[2]").click()
        driver.find_element_by_xpath("//div[@id='root']/div/div/div/main/section/div/div/div/div[3]/div/div/div[2]/div[2]/textarea").click()
        driver.find_element_by_xpath("//div[@id='root']/div/div/div/main/section/div/div/div/div[3]/div/div/div[2]/div[2]/textarea").clear()
        driver.find_element_by_xpath("//div[@id='root']/div/div/div/main/section/div/div/div/div[3]/div/div/div[2]/div[2]/textarea").send_keys("Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed non risus. Suspendisse lectus tortor, dignissim sit amet, adipiscing nec, ultricies sed, dolor. Cras elementum ultrices diam. Maecenas ligula massa, varius a, semper congue, euismod non, mi. Proin porttitor, orci nec nonummy molestie, enim est eleifend mi, non fermentum diam nisl sit amet erat. Duis semper. Duis arcu massa, scelerisque vitae, consequat in, pretium a, enim. Pellentesque congue. Ut in risus volutpat libero pharetra tempor. Cras vestibulum bibendum augue. Praesent egestas leo in pede. Praesent blandit odio eu enim. Pellentesque sed dui ut augue blandit sodales. Vestibulum ante ipsum primis in faucibus orci luctus et ultrices posuere cubilia curae; Aliquam nibh. Mauris ac mauris sed pede pellentesque fermentum. Maecenas adipiscing ante non diam sodales hendrerit. Ut velit mauris, egestas sed, gravida nec, ornare ut, mi. Aenean ut orci vel massa suscipit pulvinar. Nulla sollicitudin. Integer facilisis ligula non orci interdum, sed varius libero feugiat.")
        driver.find_element_by_xpath("//div[@id='root']/div/div/div/main/section/div/div/div/div[3]/div/div/div[2]/div[3]/div[2]/button/span").click()
        driver.find_element_by_xpath("//div[@id='root']/div/div/div/main/section/div/div/div/div[4]/div/div/button[2]").click()
    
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
