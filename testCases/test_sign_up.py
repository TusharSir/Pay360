import time

import allure
import pytest
from faker import Faker

from Utilities.Logger import log_generator_class  # user define class import
from pageObjects.Login_Page import Login_Page_Class # user define class import
from pageObjects.Sign_up import Signup_Page_Class # user define class import

from Utilities.Read_Config import ReadConfigClass  # user define class import

@pytest.mark.usefixtures("browser_setup") # new

class Test_SignUp:
    driver = None # new
    username = ReadConfigClass.get_data_for_email()
    password = ReadConfigClass.get_data_for_password()
    signup_url = ReadConfigClass.get_signup_url()
    log = log_generator_class.loggen_method()

    @allure.severity(allure.severity_level.CRITICAL)
    @allure.title("Verify Signup Url")
    @allure.description("This test case is to validate Pay360 Sign Up functionality ")
    @allure.link("link")
    @allure.story("Story 1")
    @allure.epic("Epic 1")
    @allure.tag("smoke", "regression", "Signup")
    @pytest.mark.smoke
    @pytest.mark.regression
    def test_sign_up_003(self):
        fake = Faker()
        fullname = fake.name()
        fake_username = fake.user_name()
        self.log.info("test_sign_up_003 is Started")
        self.log.info("Openning Browser")
        self.driver.get(self.signup_url)
        self.log.info(f"Go to this Url--> {self.signup_url}")
        self.sp = Signup_Page_Class(self.driver)
        self.sp.enter_fullname(f"{fullname}")
        self.log.info(f"Entering FullName--> ")
        self.sp.enter_username(f"{fake_username}")
        self.log.info(f"Entering Username--> " )
        self.sp.click_role_dropdown("ADMIN")
        self.log.info(f"Select Dropdown as ADMIN")
        self.sp.enter_password("credence@12345")
        self.log.info(f"Entering Password--> ")
        self.sp.enter_confirm_password("credence@12345")
        self.log.info(f"Entering confirm_pass--> ")
        self.sp.click_create_account()
        self.log.info(f"CLicking Create Account--> ")
        time.sleep(2)
        if self.sp.verify_success_msg()=="Pass":
            self.driver.save_screenshot(
                "Screenshots\\test_sign_up_003_passed.png")
            allure.attach(self.driver.get_screenshot_as_png(),
                          name="test_sign_up_003_passed",
                          attachment_type=allure.attachment_type.PNG)
            self.log.info(f"test_sign_up_003 is Passed")
            assert True
        else:
            self.log.info("test_sign_up_003 is failed")
            self.driver.save_screenshot(
                "Screenshots\\test_sign_up_003_failed.png")
            allure.attach(self.driver.get_screenshot_as_png(),
                          name="test_sign_up_003_failed",
                          attachment_type=allure.attachment_type.PNG)
            assert False
        self.log.info("test_sign_in_003 is completed")





