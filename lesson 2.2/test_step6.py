import math
import time
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://SunInJuly.github.io/execute_script.html")

# Считываем x и считаем функцию
x = float(driver.find_element(By.ID, "input_value").text)
result = math.log(abs(12 * math.sin(x)))

# Вводим ответ
answer_field = driver.find_element(By.ID, "answer")
answer_field.clear()
answer_field.send_keys(str(result))

checkbox = driver.find_element(By.ID, "robotCheckbox")
driver.execute_script("arguments[0].click();", checkbox)

radio = driver.find_element(By.ID, "robotsRule")
driver.execute_script("arguments[0].click();", radio)

submit = driver.find_element(By.CSS_SELECTOR, "button[type='submit']")
driver.execute_script("arguments[0].click();", submit)

alert = driver.switch_to.alert
print(f"Ответ: {alert.text}")
alert.accept()

driver.quit()