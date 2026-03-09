import math
import time
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("http://suninjuly.github.io/redirect_accept.html")

# Нажимаем кнопку
driver.find_element(By.CSS_SELECTOR, "button").click()

# Переключаемся на новую вкладку
driver.switch_to.window(driver.window_handles[1])

# Решаем капчу
x = float(driver.find_element(By.ID, "input_value").text)
result = math.log(abs(12 * math.sin(x)))

answer_field = driver.find_element(By.ID, "answer")
answer_field.clear()
answer_field.send_keys(str(result))

submit = driver.find_element(By.CSS_SELECTOR, "button[type='submit']")
driver.execute_script("arguments[0].click();", submit)

alert = driver.switch_to.alert
print(f"Ответ: {alert.text}")
alert.accept()

time.sleep(10)
driver.quit()