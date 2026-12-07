from selenium import webdriver
from selenium.webdriver.firefox.options import Options
import pytest
from config import BASE_URL, HOME_PATH

@pytest.fixture(scope="module")
def _browser():
    options=Options(); options.add_argument("-headless")
    browser=webdriver.Firefox(options=options); browser.set_window_size(1440,1000)
    browser.get(BASE_URL + HOME_PATH)
    yield browser
    browser.quit()

@pytest.fixture
def driver(_browser):
    _browser.get(BASE_URL + HOME_PATH)
    return _browser
