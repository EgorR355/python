import pytest
from selenium import webdriver


@pytest.fixture
def chrome_driver():
    """Фикстура для Chrome WebDriver."""
    browser = webdriver.Chrome()
    browser.maximize_window()
    yield browser
    browser.quit()


@pytest.fixture
def firefox_driver():
    """Фикстура для Firefox WebDriver."""
    browser = webdriver.Firefox()
    browser.maximize_window()
    yield browser
    browser.quit()
