import os
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from datetime import datetime
import time

driver = webdriver.Chrome()
# Path to your ChromeDriver (replace with actual path if needed)
driver_path = r'C:\Users\Anusha\Downloads\New folder\chromedriver-win64\chromedriver.exe' 

chrome_user_profile_path = r"C:\Users\Anusha\AppData\Local\Google\Chrome\User Data"  # Adjust the path as needed

if os.path.exists(chrome_user_profile_path):
    print("Path is accessible ✅")
else:
    print("Path is NOT accessible ❌")

today_date = datetime.today().strftime('%Y-%m-%d')

# Set up Chrome options
options = webdriver.ChromeOptions()
options.add_argument(f"user-data-dir={chrome_user_profile_path}")  # Point to your Chrome user data directory
options.add_argument("--profile-directory=Default")  # Use the "Default" profile or specify another profile
print(options.arguments)

# Set up ChromeDriver Service
service = Service(driver_path)

# Initialize ChromeDriver
driver = webdriver.Chrome(service=service ,options=options)


# Step 1: Open the Amadeus Selling Platform login page
driver.get('https://www.sellingplatformconnect.amadeus.com')

# Wait for the page to load
time.sleep(3)

# Step 2: Enter login credentials
username = driver.find_element(By.ID, 'usernameInput')  # Example, update with actual field name
officeid = driver.find_element(By.ID,'officeIdInput')
password = driver.find_element(By.ID, 'passwordInput')  # Example, update with actual field name


# Step 3: Send the login credentials (replace with actual credentials), Kept empty as the data is already saved in user_profile 
username.send_keys('')  # Replace with your username
officeid.send_keys('')
password.send_keys('')  # Replace with your password

# Step 4: Submit the form
password.send_keys(Keys.RETURN)

# Wait for the login to complete (adjust as needed), adjust the time according to system processing speed 
time.sleep(25)

new_command_button = driver.find_element(By.ID, 'navbar_desktop_toolbar_new')
new_command_button.click()

# Wait for the command input field to appear
time.sleep(5)

file_path = r"C:\Users\Anusha\PyCharmMiscProject\test.txt"

with open(file_path, "r") as file:
    commands = file.readlines()

command_input = driver.find_element(By.CLASS_NAME, "cmdPromptInput")

skip_lines = 0  # Counter to track lines to skip

start_time = time.time()

count:int = 0
filename = f"response_{today_date}.txt"

for cmd in commands:
    if skip_lines > 0:  # If lines need to be skipped, decrement and continue
        skip_lines -= 1
        continue        #The continue statement skips the remaining code in the loop for this iteration and moves to the next cmd.

    command_input.send_keys(cmd.strip())  # Remove extra spaces/newline
    command_input.send_keys(Keys.RETURN)  # Press Enter
    time.sleep(2)

    try:
        response_element = WebDriverWait(driver, 1).until(
            EC.presence_of_element_located((By.XPATH, "//*[contains(@id, 'text3270_p_')]"))
        )
        response_text = response_element.text.strip()
        count += 1
        print("Total PNR : "+ count)
        with open(filename, "a") as file:
            file.write(response_text + "\n")

    except:
        response_text = "No response received"



    # Check for invalid responses and handle skipping logic
    if not any(keyword in response_text for keyword in ["No response received", "END OF TRANSACTION COMPLETE"]):
        if "INVALID" in response_text.upper() or "NO MATCH FOR RECORD LOCATOR" in response_text.upper():
            command_input.send_keys("IG")  # Type IG
            command_input.send_keys(Keys.ENTER)  # Press Enter
            time.sleep(2)  # Wait before proceeding
            skip_lines = 7  # Skip next 7 lines

        elif "RESTRICTED - ADD NAME ELEMENT FIRST" in response_text.upper():
            command_input.send_keys("IG")
            command_input.send_keys(Keys.ENTER)
            time.sleep(2)
            skip_lines = 2  # Skip next 2 lines

        elif "NEED TICKETING ARRANGEMENT" in response_text.upper():
            command_input.send_keys("IG")
            command_input.send_keys(Keys.ENTER)
            time.sleep(2)

end_time = time.time()
total_time = end_time - start_time
print(f"\nTotal execution time: {total_time:.2f} seconds")
time.sleep(20)

print("Process Completed ✅")
# Step 5: Close the browser after process completed
driver.quit()