import pytest
from selenium import webdriver

def pytest_addoption(parser):
    parser.addoption("--browser")

@pytest.fixture(scope="class")
def browser_setup(request):
    browser=request.config.getoption("--browser")
    if browser=="chrome":
        print("launching chrome browser")
        driver=webdriver.Chrome()

    elif browser=="firefox":
        print("launching firefox browser")
        driver=webdriver.Firefox()

    elif browser=='edge':
        print("launching edge browser")
        driver=webdriver.Edge()

    elif browser=="headless":
        print("executing headless")
        chrome_option=webdriver.ChromeOptions()
        chrome_option.add_argument("--headless")
        driver=webdriver.Chrome(options=chrome_option)

    else:
        print("launching firefox browser")
        driver=webdriver.Firefox()
    driver.maximize_window()
    driver.implicitly_wait(10)
    request.cls.driver=driver

    yield driver
    driver.quit()

