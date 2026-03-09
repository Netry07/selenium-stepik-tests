import time
import pytest
from selenium import webdriver
from pages.product_page import ProductPage
from pages.basket_page import BasketPage
from pages.login_page import LoginPage

URL = "http://selenium1py.pythonanywhere.com/catalogue/coders-at-work_207/?promo=offer0"
PRODUCT_URL = "http://selenium1py.pythonanywhere.com/en-gb/catalogue/the-city-and-the-stars_95/"
LOGIN_URL = "http://selenium1py.pythonanywhere.com/en-gb/accounts/login/"


@pytest.fixture
def browser():
    driver = webdriver.Chrome()
    yield driver
    driver.quit()

@pytest.mark.need_review
def test_guest_can_add_product_to_basket(browser):
    page = ProductPage(browser, URL)
    page.open()
    product_name = page.get_product_name()
    product_price = page.get_product_price()
    page.add_to_basket()
    page.solve_quiz_and_get_code()
    page.should_be_success_message_with_product_name(product_name)
    page.should_be_correct_basket_price(product_price)


def test_guest_cant_see_success_message(browser):
    page = ProductPage(browser, URL)
    page.open()
    page.should_not_be_success_message()


@pytest.mark.xfail
def test_guest_cant_see_success_message_after_adding_product_to_basket(browser):
    page = ProductPage(browser, URL)
    page.open()
    page.add_to_basket()
    page.solve_quiz_and_get_code()
    page.should_not_be_success_message()


@pytest.mark.xfail
def test_message_disappeared_after_adding_product_to_basket(browser):
    page = ProductPage(browser, URL)
    page.open()
    page.add_to_basket()
    page.solve_quiz_and_get_code()
    page.should_be_disappeared_success_message()


def test_guest_should_see_login_link_on_product_page(browser):
    page = ProductPage(browser, PRODUCT_URL)
    page.open()
    page.should_be_login_link()

@pytest.mark.need_review
def test_guest_can_go_to_login_page_from_product_page(browser):
    page = ProductPage(browser, PRODUCT_URL)
    page.open()
    page.go_to_login_page()
    assert "login" in browser.current_url, \
        f"Ожидали переход на страницу логина, но текущий URL: {browser.current_url}"

@pytest.mark.need_review
def test_guest_cant_see_product_in_basket_opened_from_product_page(browser):
    page = ProductPage(browser, PRODUCT_URL)
    page.open()
    page.go_to_basket()
    basket_page = BasketPage(browser, browser.current_url)
    basket_page.should_not_be_items_in_basket()
    basket_page.should_be_empty_basket_message()


class TestUserAddToBasketFromProductPage:
    @pytest.fixture(autouse=True)
    def setup(self, browser):
        email = str(time.time()) + "@fakemail.org"
        password = "Secure1234!"
        login_page = LoginPage(browser, LOGIN_URL)
        login_page.open()
        login_page.register_new_user(email, password)
        login_page.should_be_authorized_user()
        self.browser = browser

    def test_user_cant_see_success_message(self):
        page = ProductPage(self.browser, URL)
        page.open()
        page.should_not_be_success_message()

    @pytest.mark.need_review
    def test_user_can_add_product_to_basket(self):
        page = ProductPage(self.browser, URL)
        page.open()
        product_name = page.get_product_name()
        product_price = page.get_product_price()
        page.add_to_basket()
        page.solve_quiz_and_get_code()
        page.should_be_success_message_with_product_name(product_name)
        page.should_be_correct_basket_price(product_price)