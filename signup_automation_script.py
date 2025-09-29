import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.get("https://authorized-partner.netlify.app/login")
driver.maximize_window()
time.sleep(3)


signup = driver.find_element(By.XPATH, "//a[@href='/register']")
signup.click()
time.sleep(3)


checkbox = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.ID, "remember")))
checkbox.click()
time.sleep(3)

# Continue button
continue_button = WebDriverWait(driver, 6).until(
    EC.element_to_be_clickable((By.XPATH, "//button[text()='Continue' and not(@disabled)]"))
)
continue_button.click()
time.sleep(3)

# Set Up Your Account Section

#invalid inputs for testing

first_name = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.NAME, "firstName")))
last_name = driver.find_element(By.NAME, "lastName")
email = driver.find_element(By.NAME, "email")
phone = driver.find_element(By.NAME, "phoneNumber")
password = driver.find_element(By.NAME, "password")
confirm_password = driver.find_element(By.NAME, "confirmPassword")


first_name.send_keys("")
time.sleep(2)
last_name.send_keys("Shakya")
time.sleep(2)
email.send_keys("email.com")
time.sleep(2)
phone.send_keys("9843668879")
time.sleep(2)
password.send_keys("123456")
time.sleep(2)
confirm_password.send_keys("654321")
time.sleep(3)

next_btn = driver.find_element(By.XPATH, "//button[contains(text(),'Next')]")
next_btn.click()
time.sleep(3)

# refreshing to clear all inputs
driver.refresh()
time.sleep(5)

first_name = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.NAME, "firstName")))
last_name = driver.find_element(By.NAME, "lastName")
email = driver.find_element(By.NAME, "email")
phone = driver.find_element(By.NAME, "phoneNumber")
password = driver.find_element(By.NAME, "password")
confirm_password = driver.find_element(By.NAME, "confirmPassword")

#valid inputs for testing
FNAME = "Ruja"
LNAME = "Shakya"
EMAIL = "tryruja@gmail.com"
PHONE = "9827110969"
PASSWORD = "Ruja@789"

first_name.send_keys(FNAME)
time.sleep(2)
last_name.send_keys(LNAME)
time.sleep(2)
email.send_keys(EMAIL)
time.sleep(2)
phone.send_keys(PHONE)
time.sleep(2)
password.send_keys(PASSWORD)
time.sleep(2)
confirm_password.send_keys(PASSWORD)
time.sleep(2)

next_btn = driver.find_element(By.XPATH, "//button[contains(text(),'Next')]")
next_btn.click()
time.sleep(3)
