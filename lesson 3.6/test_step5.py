import math
import time
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
# Не забудьте поменять на свой логин и пароль!!
LOGIN = "your_login"
PASSWORD = "your_password"

urls = [
    "https://stepik.org/lesson/236895/step/1",
    "https://stepik.org/lesson/236896/step/1",
    "https://stepik.org/lesson/236897/step/1",
    "https://stepik.org/lesson/236898/step/1",
    "https://stepik.org/lesson/236899/step/1",
    "https://stepik.org/lesson/236903/step/1",
    "https://stepik.org/lesson/236904/step/1",
    "https://stepik.org/lesson/236905/step/1",
]

@pytest.mark.parametrize("url", urls)
def test_stepik_answer(url):
    driver = webdriver.Chrome()

    try:
        wait = WebDriverWait(driver, 15)

        # Авторизация
        driver.get("https://stepik.org/login")

        wait.until(EC.visibility_of_element_located((By.ID, "id_login_email"))).send_keys(LOGIN)
        wait.until(EC.visibility_of_element_located((By.ID, "id_login_password"))).send_keys(PASSWORD)
        wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "button.sign-form__btn"))).click()

        wait.until(EC.presence_of_element_located(
            (By.CSS_SELECTOR, "img.navbar__profile-img")
        ))

        driver.get(url)

        # Ждём поле ввода
        input_field = wait.until(EC.presence_of_element_located(
            (By.CSS_SELECTOR, "textarea.ember-text-area")
        ))
        input_field.clear()

        # Считаем ответ прямо перед отправкой
        answer = math.log(int(time.time()))
        input_field.send_keys(str(answer))

        # Нажимаем "Отправить"
        wait.until(EC.element_to_be_clickable(
            (By.CSS_SELECTOR, "button.submit-submission")
        )).click()

        feedback = wait.until(EC.presence_of_element_located(
            (By.CSS_SELECTOR, "p.smart-hints__hint")
        ))

        feedback_text = feedback.text
        assert feedback_text == "Correct!", \
            f"Ожидали 'Correct!', но получили: '{feedback_text}' на странице {url}"

    finally:
        driver.quit()