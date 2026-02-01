import pytest

from stack_system import BrowserBackSimulator
from errors import EmptyStackError


def test_open_and_back(browser: BrowserBackSimulator):
    msg1 = browser.open("google.com")
    assert msg1 == "Opened google.com"

    msg2 = browser.open("wikipedia.org", title="Wikipedia")
    assert msg2 == "Opened Wikipedia"

    back_msg = browser.back()
    assert back_msg == "Back to google.com"


def test_back_empty_or_single(browser: BrowserBackSimulator):
    with pytest.raises(EmptyStackError):
        browser.back()

    browser.open("example.com")
    with pytest.raises(EmptyStackError):
        browser.back()
