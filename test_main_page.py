import uuid

import pytest

from pages.main_page import MainPage

MAIN_PAGE_URL = "http://selenium1py.pythonanywhere.com/"


@pytest.mark.smoke
def test_guest_can_go_to_login_page(browser):
    page = MainPage(browser, MAIN_PAGE_URL)
    page.open()
    login_page = page.go_to_login_page()
    login_page.should_be_login_page()


@pytest.mark.smoke
def test_guest_should_see_login_link(browser):
    page = MainPage(browser, MAIN_PAGE_URL)
    page.open()
    page.should_be_login_link()


@pytest.mark.regression
def test_guest_can_register(browser):
    page = MainPage(browser, MAIN_PAGE_URL)
    page.open()
    login_page = page.go_to_login_page()
    login_page.should_be_login_page()
    email = f"stepik_test_{uuid.uuid4().hex[:10]}@example.com"
    password = "StrongPassword123!"
    login_page.register_new_user(email, password)
    assert "Thanks for registering" in browser.page_source or "registration" in browser.current_url
