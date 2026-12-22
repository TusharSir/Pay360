# username
# password
# login button
# menu button
# logout
import time

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait


class Login_Page_Class:
    text_username = "//input[@placeholder='Enter your username']"
    text_password = "//form[@id='login-form']//input[@name='password']"
    sign_in_button = "//button[contains(text(),'Sign in →')]"
    signup_link = "//a[@id='show-signup']"
    sign_out_button = "//button[@id='logout']"
    verify_p = "//h1[@id='page-title']"


    def __init__(self, driver):
        self.driver = driver

    def enter_username(self,username):
        self.driver.find_element(By.XPATH, self.text_username).send_keys(username)

    def enter_password(self,password):
        self.driver.find_element(By.XPATH, self.text_password).send_keys(password)

    def click_sign_in(self):
        self.driver.find_element(By.XPATH, self.sign_in_button).click()

    def click_signup(self):
        self.driver.find_element(By.XPATH, self.signup_link).click()


    def verify_page(self):
        try:
            # Wait to load menu button
            WebDriverWait(self.driver, 5).until(expected_conditions.visibility_of_element_located((By.XPATH, self.verify_p)))
            return "Pass"
        except:
            return "Fail"

        # //self.driver.find_element(By.XPATH, self.verify_p)

    def click_sign_out(self):
        self.driver.find_element(By.XPATH, self.sign_out_button).click()

    # def verify_menu(self):
    #     try:
    #         # Wait to load menu button
    #         WebDriverWait(self.driver, 5).until(expected_conditions.visibility_of_element_located((By.XPATH, "//a[@role='button']")))
    #         return "Pass"
    #     except:
    #         return "Fail"



