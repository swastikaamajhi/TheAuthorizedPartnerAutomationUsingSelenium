import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
from selenium.common.exceptions import TimeoutException

chrome_options = Options()
chrome_options.add_argument("--start-maximized")
driver = webdriver.Chrome(options=chrome_options)

wait = WebDriverWait(driver, 10)

try:
    driver.get('https://authorized-partner.vercel.app/')
    wait.until(EC.presence_of_element_located((By.XPATH, "//a[@class='px-4 flex items-center gap-2']")))
    time.sleep(15)

    def click_element(driver, xpath):
        element = wait.until(EC.element_to_be_clickable((By.XPATH, xpath)))
        element.click()

    def send_keys_to_element(driver, xpath, keys):
        element = wait.until(EC.element_to_be_clickable((By.XPATH, xpath)))
        element.send_keys(keys)

    def clear(driver, xpath):
        element = wait.until(EC.element_to_be_clickable((By.XPATH, xpath)))
        element.clear()

    # Click login button and wait for navigation
    login_button_landing_page = "//a[@class='px-4 flex items-center gap-2']"
    click_element(driver, login_button_landing_page)
    wait.until(EC.presence_of_element_located((By.XPATH, "//a[normalize-space()='Sign Up']")))
    print("Login button clicked, navigated to login page")
    time.sleep(5)

    # Click signup button
    signup_button = "//a[normalize-space()='Sign Up']"
    click_element(driver, signup_button)
    wait.until(EC.presence_of_element_located((By.XPATH, "//button[@id='remember']")))
    print("Signup button clicked")
    time.sleep(5)

    # Handle remember checkbox
    remember_checkbox_terms_security = "//button[@id='remember']"
    checkbox = wait.until(EC.element_to_be_clickable((By.XPATH, remember_checkbox_terms_security)))
    if not checkbox.is_selected():
        checkbox.click()
    print("Checkbox checked")
    time.sleep(5)

    continue_button = "//button[text()='Continue']"
    button = wait.until(EC.element_to_be_clickable((By.XPATH, continue_button)))
    if button.is_enabled():
        original_url = driver.current_url
        driver.execute_script("arguments[0].click();", button)
        print("Continue button clicked via JS")

        try:
            wait.until(lambda d: d.current_url != original_url)
            print("Navigated to next page")
        except TimeoutException:
            print("No redirect detected—check if form needs more data or if it's an SPA update")
    else:
        print("Button is disabled")
    time.sleep(5)

    firstname_input="//input[@name='firstName']"
    send_keys_to_element(driver,firstname_input,"swastika")
    print(f'First name entered')
    time.sleep(5)

    lastname_input="//input[@id='«r1»-form-item']"
    send_keys_to_element(driver,lastname_input,"Majhi")
    print(f"Last name entered")
    time.sleep(5)

    email_input="//input[@id='«r2»-form-item']"
    send_keys_to_element(driver,email_input,"majhiswastika715@gmail.com")
    print(f"email input entered ")
    time.sleep(5)

    phone_number="//input[@id='«r4»-form-item']"
    send_keys_to_element(driver,phone_number,"9804323430")
    print(f"phone number entered")
    time.sleep(5)

    password_input="//input[@name='password']"
    send_keys_to_element(driver,password_input,"Swastika@123")
    print(f"password entered")
    time.sleep(5)

    confirm_password=" //input[@name='confirmPassword']"
    send_keys_to_element(driver,confirm_password,"Swastika@123")
    print(f"password confirmed")
    time.sleep(2)

    next_button="//button[normalize-space()='Next']"
    click_element(driver,next_button)
    try:
        click_element(driver, next_button)
        print("Next button clicked successfully")
        # Optional: Wait for next page or confirmation
        wait.until(EC.presence_of_element_located((By.XPATH, "//some-element-on-next-page")))  # Replace with real XPath
    except TimeoutException:
        print("ERROR: Next button not clickable. Check if it's enabled, visible, or if the XPath is wrong.")
        driver.save_screenshot('debug_next.png')  # Check this file
        raise  # Stops the script for debugging


finally:
    driver.quit()