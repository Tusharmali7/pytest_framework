import pytest
from pytest_metadata.plugin import metadata_key
from selenium import webdriver
'''
def pytest_adoption(parser):
    parser.addoption("--browser", action="store", default="chrome",
                     help="specify the browser: chrome or edge or firefox")

@pytest.fixture
def browser(request):
    return request.config.getoption("--browser")

@pytest.fixture
def setup(browser):
    global driver
    if browser == "chrome":
        driver = webdriver.Chrome()
    elif browser == "edge":
        driver = webdriver.Edge()
    elif browser == "firefox":
        driver = webdriver.Firefox()
    else:
        raise ValueError("Unsupported browser")
    return driver'''

########## for pytest html reports ##########

# hook for adding environment info in HTML report
def pytest_configure(config):
    config.stash[metadata_key]['Project Name'] = 'Ecommerce Project, nopcommerce'
    config.stash[metadata_key]['Test Module Name'] = 'Admin Login Tests'
    config.stash[metadata_key]['Tester Name'] = 'Tushar'


# hook for delete/modify environment info in html report
@pytest.hookimpl(optionalhook=True)
def pytest_metadata(metadata):
    metadata.pop('JAVA_HOME', None)
    metadata.pop('Plugins', None)

@pytest.fixture()
def login_to_gmail():
    print("Login Success") #using fixture it will execute before the parent function
    yield #yield it execute after the parent function
    print("Logout Success")

@pytest.fixture(scope="class")
def connect_to_db():
    print("DB connect successfully") #we connect db as before define scope
    yield #yield it execute after the define scope
    print("DB Disconnect successfully")