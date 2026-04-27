from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
import time

# Path to your local index.html file
file_path = "file:///C:/Users/sit.lab1/Desktop/Devops Lab/index.html"

# Set up Chrome options - REMOVED headless mode to show browser
chrome_options = Options()
# chrome_options.add_argument("--headless=new")  # Commented out to show browser
chrome_options.add_argument("--start-maximized")

driver = webdriver.Chrome(options=chrome_options)
driver.get(file_path)

try:
    # Check page title
    assert "Admission Form" in driver.title, "Page title does not match"

    # Fill in the form fields
    name_input = driver.find_element(By.ID, "name")
    email_input = driver.find_element(By.ID, "email")
    phone_input = driver.find_element(By.ID, "phone")
    dob_input = driver.find_element(By.ID, "dob")
    gender_select = driver.find_element(By.ID, "gender")
    course_select = driver.find_element(By.ID, "course")

    name_input.send_keys("John Doe")
    email_input.send_keys("john.doe@example.com")
    phone_input.send_keys("+1234567890")
    dob_input.send_keys("2000-05-15")
    gender_select.find_element(By.XPATH, "//option[. = 'Male']").click()
    course_select.find_element(By.XPATH, "//option[. = 'Computer Science']").click()

    # Submit the form
    submit_button = driver.find_element(By.XPATH, "//button[@type='submit']")
    submit_button.click()

    time.sleep(2)  # Wait for the message to appear

    # Check if the thank you message is displayed
    message = driver.find_element(By.ID, "message")
    assert message.is_displayed(), "Thank you message should be visible after form submission"
    assert "Thank you for your application!" in message.text

    print("Test passed: Admission form submitted and thank you message displayed.")
    
    time.sleep(5)  # Keep browser open for 5 seconds to see the result

except Exception as e:
    print(f"Test failed: {e}")

finally:
    driver.quit()