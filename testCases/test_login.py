import time
import allure
import pytest
from faker import Faker

from Utilities.Logger import log_generator_class  # user define class import
from pageObjects.Login_Page import Login_Page_Class # user define class import

from Utilities.Read_Config import ReadConfigClass  # user define class import

@pytest.mark.usefixtures("browser_setup") # new

class Test_Login:
    driver = None # new
    username = ReadConfigClass.get_data_for_email()
    password = ReadConfigClass.get_data_for_password()
    login_url = ReadConfigClass.get_login_url()
    log = log_generator_class.loggen_method()

    @allure.severity(allure.severity_level.CRITICAL)
    @allure.title("Verify SignIn Url")
    @allure.description("This test case is to validate Pay360 Sign In title functionality ")
    @allure.link(login_url)
    @allure.story("Story 1")
    @allure.epic("Epic 1")
    @allure.tag("smoke", "regression", "login")
    @pytest.mark.smoke
    @pytest.mark.regression
    def test_Page_title_001(self):
        self.log.info("test_Page_Title_001 is started")
        self.log.info("Openning Browser")
        self.driver.get(self.login_url)
        self.log.info(f"Go to this Url--> {self.login_url}")
        if self.driver.title == "Credence Pay360 | Digital Payments & Cards":
            self.driver.save_screenshot(
                "Screenshots\\test_Page_title_001_passed.png")
            allure.attach(self.driver.get_screenshot_as_png(),
                          name="test_Page_title_001_passed",
                          attachment_type=allure.attachment_type.PNG)
            assert True
            self.log.info("test_Page_Title_001 is Passed")
            self.log.info(f"Page Title is {self.driver.title}")
        else:
            self.driver.save_screenshot(
                "Screenshots\\test_Page_title_001_failed.png")
            allure.attach(self.driver.get_screenshot_as_png(),
                          name="test_Page_title_001_failed",
                          attachment_type=allure.attachment_type.PNG)
            assert False
        self.log.info("test_Page_Title_001 is Failed")
        self.log.info("test_Page_Title_001 is Completed")

    @allure.severity(allure.severity_level.CRITICAL)
    @allure.title("Verify Login Functionality")
    @allure.description("This test case is to validate Login with valid username and password functionality ")
    @allure.link(login_url)
    @allure.story("Story 1")
    @allure.epic("Epic 1")
    @allure.tag("smoke", "regression", "login")
    @pytest.mark.smoke
    @pytest.mark.regression
    def test_sign_in_002(self):

        self.log.info("test_login_002 is Started")
        self.log.info("Openning Browser")
        self.driver.get(self.login_url)
        self.log.info(f"Go to this Url--> {self.login_url}")
        self.lp = Login_Page_Class(self.driver)
        self.lp.enter_username(self.username)
        self.log.info(f"Entering UserName--> {self.username}")
        self.lp.enter_password(self.password)
        self.log.info(f"Entering Password--> {self.password}" )
        self.lp.click_sign_in()
        self.log.info("Click Login Button")

        if self.lp.verify_page() == "Pass":
            self.driver.save_screenshot(
                "Screenshots\\test_login_002_passed.png")
            allure.attach(self.driver.get_screenshot_as_png(),
                          name="test_login_002_passed",
                          attachment_type=allure.attachment_type.PNG)
            self.lp.click_sign_out()
            self.log.info("Click Sign Out Button")
            self.log.info("test_sign_in_002 is passed")
            assert True
        else:
            self.log.info("test_sign_in_002 is failed")
            self.driver.save_screenshot(
                "Screenshots\\test_login_002_failed.png")
            allure.attach(self.driver.get_screenshot_as_png(),
                          name="test_login_002_failed",
                          attachment_type=allure.attachment_type.PNG)
            assert False

        self.log.info("test_sign_in_002 is completed")


# pytest -v -s -n=auto