import time
from selenium import webdriver
from selenium.webdriver.common.by import By
import os

# Создаём пустой .txt файл
file_path = os.path.abspath("upload.txt")
with open(file_path, "w") as f:
    pass

driver = webdriver.Chrome()
driver.get("http://suninjuly.github.io/file_input.html")

# Заполняем поля
driver.find_element(By.NAME, "firstname").send_keys("John")
driver.find_element(By.NAME, "lastname").send_keys("Doe")
driver.find_element(By.NAME, "email").send_keys("john@doe.com")

# Загружаем файл
driver.find_element(By.CSS_SELECTOR, "input[type='file']").send_keys(file_path)

driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()

alert = driver.switch_to.alert
print(f"Ответ: {alert.text}")
alert.accept()

time.sleep(10)
driver.quit()