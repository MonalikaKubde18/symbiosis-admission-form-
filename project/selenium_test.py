from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
import time

driver = webdriver.Chrome()
driver.maximize_window()

# Open your HTML form
driver.get("file:///C:/monalika/sem%206/Devops/project/index.html")

time.sleep(3)

# ================= TEST CASE 1 =================
# Valid Registration

driver.find_element(By.ID,"name").send_keys("Monalika Kubde")
driver.find_element(By.ID,"email").send_keys("monalika@gmail.com")
driver.find_element(By.ID,"password").send_keys("123456")
driver.find_element(By.ID,"confirmPassword").send_keys("123456")

driver.find_element(By.XPATH,"//input[@value='Female']").click()

course = Select(driver.find_element(By.ID,"course"))
course.select_by_visible_text("BCA")

driver.find_element(By.TAG_NAME,"button").click()

time.sleep(2)

alert = driver.switch_to.alert
print("Alert Message:", alert.text)
alert.accept()

print("Test Case 1 Passed: Valid Registration")

time.sleep(2)


# ================= TEST CASE 2 =================
# Empty Form Validation

driver.refresh()

time.sleep(2)

driver.find_element(By.TAG_NAME,"button").click()

time.sleep(2)

try:
    driver.switch_to.alert.accept()
except:
    pass

print("Test Case 2 Executed: Empty Form")

time.sleep(2)


# ================= TEST CASE 3 =================
# Password Mismatch

driver.refresh()

time.sleep(2)

driver.find_element(By.ID,"name").send_keys("Test User")
driver.find_element(By.ID,"email").send_keys("test@gmail.com")
driver.find_element(By.ID,"password").send_keys("123456")
driver.find_element(By.ID,"confirmPassword").send_keys("654321")

driver.find_element(By.XPATH,"//input[@value='Male']").click()

course2 = Select(driver.find_element(By.ID,"course"))
course2.select_by_visible_text("MBA")

driver.find_element(By.TAG_NAME,"button").click()

time.sleep(2)

try:
    driver.switch_to.alert.accept()
except:
    pass

print("Test Case 3 Executed: Password Mismatch")

time.sleep(2)


# ================= TEST CASE 4 =================
# Course Not Selected

driver.refresh()

time.sleep(2)

driver.find_element(By.ID,"name").send_keys("Test User")
driver.find_element(By.ID,"email").send_keys("test@gmail.com")
driver.find_element(By.ID,"password").send_keys("123456")
driver.find_element(By.ID,"confirmPassword").send_keys("123456")

driver.find_element(By.XPATH,"//input[@value='Female']").click()

driver.find_element(By.TAG_NAME,"button").click()

time.sleep(2)

try:
    driver.switch_to.alert.accept()
except:
    pass

print("Test Case 4 Executed: Course Not Selected")

time.sleep(2)

driver.quit()

print("All Test Cases Executed Successfully")