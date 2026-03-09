from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

driver = webdriver.Chrome()

for url in ["https://suninjuly.github.io/selects1.html", "https://suninjuly.github.io/selects2.html"]:
    driver.get(url)

    num1 = int(driver.find_element(By.ID, "num1").text)
    num2 = int(driver.find_element(By.ID, "num2").text)
    total = str(num1 + num2)

    select_element = driver.find_element(By.TAG_NAME, "select")
    select = Select(select_element)
    select.select_by_value(total)

    driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()

    alert = driver.switch_to.alert
    print(f"{url} → alert: {alert.text}")
    alert.accept()

driver.quit()