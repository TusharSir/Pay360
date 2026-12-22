from Utilities.Read_Config import Read_config_Class
from pageObjects.login import Login
from pageObjects.refund_management import Refund_management
class Base_class:
    driver = None
    username_login = Read_config_Class.get_loginusername()
    password_login = Read_config_Class.get_loginpassword()
    login_url = Read_config_Class.get_signin_url()

    def login(self):
        self.driver.get(self.login_url)
        login_page=Login(self.driver)
        login_page.enter_username(self.username_login)
        login_page.enter_password(self.password_login)
        login_page.click_signin()
        refund_mange=Refund_management(self.driver)
        refund_mange.click_refund_management_tab()

