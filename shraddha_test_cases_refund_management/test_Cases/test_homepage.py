import pytest
import time
from selenium import webdriver
from selenium.webdriver.common.by import By

from pageObjects.create_user import Create_user
from pageObjects.login import Login
from Utilities.Read_Config import Read_config_Class
from faker import Faker

@pytest.mark.usefixtures("browser_setup")
class Test_create_user:
    driver=None
    fake=Faker()
    fullname=fake.name()
    username=fake.first_name()
    role=Read_config_Class.get_role()
    password=Read_config_Class.get_password()
    confirm_password=Read_config_Class.get_password()
    create_user_url=Read_config_Class.get_create_user_url()
    signin_url=Read_config_Class.get_signin_url()
    login_username=Read_config_Class.get_loginusername()
    login_password=Read_config_Class.get_loginpassword()
    home_page_url=Read_config_Class.get_home_url()

    def test_verify_welcomepagetitle(self):
        self.driver.get(self.home_page_url)
        if self.driver.title=="Credence Pay360 | Digital Payments & Cards":
            assert True
        else:
            assert False

    def test_create_user(self):
        self.driver.get(self.create_user_url)
        self.registration=Create_user(self.driver)

        self.registration.enter_full_name(self.fullname)
        self.registration.enter_username(self.username)
        self.registration.select_role(self.role)
        self.registration.enter_password(self.password)
        self.registration.enter_confirm_password(self.confirm_password)
        self.registration.click_create_button()
        message=self.driver.find_element(By.ID,"signup-message").text
        if message==(f"Success: Account created successfully. Username: {self.username}. "
                     "ADMIN access is active. Select Continue to sign in."):
            print("user is created")
        else:
            print(message)

    def test_login(self):
        self.driver.get(self.signin_url)
        self.login_page=Login(self.driver)

        self.login_page.enter_username(self.login_username)
        self.login_page.enter_password(self.login_password)
        self.login_page.click_signin()

