from selenium.webdriver.common.by import By

class Login:
    username_xpath= '//*[@id="login-form"]/label[1]/input'
    password_xpath= '//*[@id="login-form"]/label[2]/span/input'
    signin_button_xpath= "/html/body/div[1]/main[2]/form/button"

    def __init__(self,driver):
        self.driver=driver

    def enter_username(self,username):
        self.driver.find_element(By.XPATH,self.username_xpath).send_keys(username)

    def enter_password(self,passwrd):
        self.driver.find_element(By.XPATH,self.password_xpath).send_keys(passwrd)

    def click_signin(self):
        self.driver.find_element(By.XPATH,self.signin_button_xpath).click()