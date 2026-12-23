import time

from Utilities.Read_Config import ReadConfigClass
from pageObjects.Login_Page import Login_Page_Class
from pageObjects.refund_management import Refund_management
class Base_class:
    driver = None
    username_login = ReadConfigClass.get_data_for_email()
    password_login = ReadConfigClass.get_data_for_password()
    login_url = ReadConfigClass.get_login_url()

    def login(self):
        self.driver.get(self.login_url)
        login_page=Login_Page_Class(self.driver)
        login_page.enter_username(self.username_login)
        login_page.enter_password(self.password_login)
        login_page.click_sign_in()
        refund_mange=Refund_management(self.driver)
        refund_mange.click_refund_management_tab()

