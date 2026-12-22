import time

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support.select import Select

class Signup_Page_Class:
    text_full_name="//input[@placeholder='Enter full name']"
    text_username="//input[@placeholder='Choose a username']"
    role_dropdown="//select[@name='role']"
    text_password="//form[@id='signup-form']//input[@name='password']"
    text_confirm_password="input[name='confirm_password']"
    create_account_button="/html[1]/body[1]/div[1]/main[1]/form[1]/button[1]"
    msg_success= "//p[@id='signup-message']"

    def __init__(self, driver):
        self.driver = driver

    def enter_fullname(self,fullname):
        self.driver.find_element(By.XPATH, self.text_full_name).send_keys(fullname)

    def enter_username(self,username):
        self.driver.find_element(By.XPATH, self.text_username).send_keys(username)

    def click_role_dropdown(self,role):
        dropdown = Select(
            self.driver.find_element(By.XPATH, self.role_dropdown)
        )
        dropdown.select_by_visible_text(role)

    def enter_password(self,password):
        self.driver.find_element(By.XPATH, self.text_password).send_keys(password)

    def enter_confirm_password(self,confirm_password):
        self.driver.find_element(By.CSS_SELECTOR, self.text_confirm_password).send_keys(confirm_password)

    def click_create_account(self):

        self.driver.find_element(By.XPATH, self.create_account_button).click()
        time.sleep(5)

    def verify_success_msg(self):
        try:
                # Wait to load menu button
            element = WebDriverWait(self.driver, 5).until(
                expected_conditions.visibility_of_element_located((By.XPATH, self.msg_success)))
            msg=  element.text
            if "Success: Account created successfully." in msg:
                return "Pass"
            else:
                return "Fail"
        except:
            return "Fail"



        #// p[ @ id = 'signup-message']

        #Success: Account created successfully. Username: helloworld. ADMIN access is active. Select Continue to sign in.
