from .base_page import BasePage
from selenium.webdriver.common.by import By


class ProductPage(BasePage):
    ADD_TO_BASKET_BTN = (By.CSS_SELECTOR, "button.btn-add-to-basket")
    PRODUCT_NAME = (By.CSS_SELECTOR, "div.product_main h1")
    PRODUCT_PRICE = (By.CSS_SELECTOR, "p.price_color")
    SUCCESS_MESSAGE = (By.CSS_SELECTOR, "div.alert-success .alertinner strong")
    BASKET_PRICE = (By.CSS_SELECTOR, "div.alert-info .alertinner strong")

    def add_to_basket(self):
        self.browser.find_element(*self.ADD_TO_BASKET_BTN).click()

    def get_product_name(self):
        return self.browser.find_element(*self.PRODUCT_NAME).text

    def get_product_price(self):
        return self.browser.find_element(*self.PRODUCT_PRICE).text

    def should_be_success_message_with_product_name(self, product_name):
        message = self.browser.find_element(*self.SUCCESS_MESSAGE).text
        assert message == product_name, \
            f"Ожидали '{product_name}' в сообщении об успехе, но получили '{message}'"

    def should_be_correct_basket_price(self, product_price):
        basket_price = self.browser.find_element(*self.BASKET_PRICE).text
        assert basket_price == product_price, \
            f"Ожидали цену корзины '{product_price}', но получили '{basket_price}'"

    def should_not_be_success_message(self):
        assert self.is_not_element_present(*self.SUCCESS_MESSAGE), \
            "Сообщение об успехе присутствует на странице, но не должно быть"

    def should_be_disappeared_success_message(self):
        assert self.is_disappeared(*self.SUCCESS_MESSAGE), \
            "Сообщение об успехе не исчезло со страницы"