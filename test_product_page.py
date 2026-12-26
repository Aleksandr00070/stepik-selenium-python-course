import pytest

from pages.product_page import ProductPage

PRODUCT_URL = "http://selenium1py.pythonanywhere.com/catalogue/coders-at-work_207/"


@pytest.mark.smoke
def test_guest_can_add_product_to_basket(browser):
    page = ProductPage(browser, PRODUCT_URL)
    page.open()
    page.should_be_add_to_basket_button()
    page.add_product_to_basket()
    page.should_be_success_message_with_product_name()
    page.should_be_basket_total_equal_product_price()


@pytest.mark.regression
def test_guest_can_add_product_to_basket_with_promo(browser):
    page = ProductPage(browser, PRODUCT_URL + "?promo=newYear")
    page.open()
    page.should_be_add_to_basket_button()
    page.add_product_to_basket()
    page.solve_quiz_and_get_code()
    page.should_be_success_message_with_product_name()
    page.should_be_basket_total_equal_product_price()


@pytest.mark.regression
def test_guest_cant_see_success_message(browser):
    page = ProductPage(browser, PRODUCT_URL)
    page.open()
    page.should_not_be_success_message()


@pytest.mark.xfail(reason="Success message does not disappear on the site")
def test_message_disappeared_after_adding_product_to_basket(browser):
    page = ProductPage(browser, PRODUCT_URL)
    page.open()
    page.add_product_to_basket()
    page.should_disappear_success_message()


@pytest.mark.smoke
def test_guest_should_see_login_link_on_product_page(browser):
    page = ProductPage(browser, PRODUCT_URL)
    page.open()
    page.should_be_login_link()


@pytest.mark.smoke
def test_guest_can_go_to_login_page_from_product_page(browser):
    page = ProductPage(browser, PRODUCT_URL)
    page.open()
    login_page = page.go_to_login_page()
    login_page.should_be_login_page()
