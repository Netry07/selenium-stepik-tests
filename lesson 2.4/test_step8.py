import math
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.get("http://suninjuly.github.io/explicit_wait2.html")

# Ждём пока цена станет $100
wait = WebDriverWait(driver, 12)
wait.until(EC.text_to_be_present_in_element((By.ID, "price"), "$100"))

# Нажимаем Book
driver.find_element(By.CSS_SELECTOR, "button").click()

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