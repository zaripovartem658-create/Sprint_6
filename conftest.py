import pytest
from selenium import webdriver
from selenium.webdriver.firefox.options import Options

from page_objects.pages import BASE_URL


@pytest.fixture(scope="module")
def _browser():
    options = Options()
    options.add_argument("-headless")
    browser = webdriver.Firefox(options=options)
    browser.set_window_size(1440, 1000)
    browser.get(BASE_URL)
    yield browser
    browser.quit()


@pytest.fixture
def driver(_browser):
    _browser.get(BASE_URL)
    return _browser
