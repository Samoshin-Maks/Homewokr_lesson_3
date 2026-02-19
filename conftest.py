import pytest
from selene import browser


@pytest.fixture
def browser_size():
    browser.driver.set_window_size(1400, 1200)