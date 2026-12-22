import configparser

config = configparser.RawConfigParser()
config.read(".\\Configurations\\config.ini")

class ReadConfigClass:

    @staticmethod
    def get_data_for_email():
        username = config.get("login_data", "username")
        return username

    @staticmethod
    def get_data_for_password():
        password = config.get("login_data", "password")
        return password


    @staticmethod
    def get_login_url():
        login_url = config.get("app urls", "login_url")
        return login_url

    @staticmethod
    def get_signup_url():
        signup_url = config.get("app urls", "signup_url")
        return signup_url





