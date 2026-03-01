import pytest
from selenium import webdriver
from pytest_metadata.plugin import metadata_key

#Running test on spedific browser
def pytest_addoption(parser):
    parser.addoption("--browser", action="store" , default="chrome" , help="Specify the browser : chrome or firefox or edge")

@pytest.fixture
def browser(request):
    return request.config.getoption("--browser")

@pytest.fixture()
def setup(browser):
    global driver
    if browser == "chrome":
        driver=webdriver.Chrome()
    elif browser == "firefox":
        driver=webdriver.Firefox()
    elif browser == "edge":
        driver=webdriver.Edge()
    else:
        raise ValueError("Unsupported Browser")
    return driver

##########pytest html reports : adding the hooks in the report (Additional information)################
def pytest_configure(config):
    config.stash[metadata_key]['Project Name']='Ecommerce'
    config.stash[metadata_key]['Test Module Name'] = 'Admin Login Tests'
    config.stash[metadata_key]['Tester Name'] = 'Shreya'

#beloww details need to delete/modify from thr html report######
@pytest.mark.optionalhook
def pytest_metadata(metadata):
    metadata.pop('JAVA_HOME',None)
    metadata.pop('Plugins',None)