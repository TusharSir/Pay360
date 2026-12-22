from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select
from webdriver_manager.core import driver

class Create_user:
    full_name_name= "name"
    username_name= "username"
    select_roles_name= "role"
    password_name= "password"
    confirm_password_name= "confirm_password"
    create_account_button_xpath= "/html/body/div[1]/main[1]/form/button"


    def __init__(self,driver):
        self.driver= driver

    def enter_full_name(self,full_name):
        self.driver.find_element(By.NAME, self.full_name_name).send_keys(full_name)

    def enter_username(self,username):
        self.driver.find_element(By.NAME,self.username_name).send_keys(username)

    def select_role(self,role):
        roles=self.driver.find_element(By.NAME,self.select_roles_name)
        select=Select(roles)
        select.select_by_visible_text(role)

    def enter_password(self,passwrd):
        self.driver.find_element(By.NAME,self.password_name).send_keys(passwrd)

    def enter_confirm_password(self,conf_passwrd):
        self.driver.find_element(By.NAME,self.confirm_password_name).send_keys(conf_passwrd)

    def click_create_button(self):
        self.driver.find_element(By.XPATH,self.create_account_button_xpath).click()



