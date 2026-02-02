import os
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

driver = webdriver.Chrome()
# Path to your ChromeDriver (replace with actual path if needed)
driver_path = r'C:\Users\Anusha\Downloads\New folder\chromedriver-win64\chromedriver.exe'  # Ensure this includes the correct .exe extension

chrome_user_profile_path = r"C:\Users\Anusha\AppData\Local\Google\Chrome\User Data"  # Adjust the path as needed

if os.path.exists(chrome_user_profile_path):
    print("Path is accessible ✅")
else:
    print("Path is NOT accessible ❌")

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
# You need to replace the below selectors with the actual ones after inspecting the page
username = driver.find_element(By.ID, 'usernameInput')  # Example, update with actual field name
officeid = driver.find_element(By.ID,'officeIdInput')
password = driver.find_element(By.ID, 'passwordInput')  # Example, update with actual field name


# Step 3: Send the login credentials (replace with actual credentials)
username.send_keys('')  # Replace with your username
officeid.send_keys('')
password.send_keys('')  # Replace with your password

# Step 4: Submit the form (press Enter to login)
password.send_keys(Keys.RETURN)

# Wait for the login to complete (adjust as needed)
time.sleep(25)

new_command_button = driver.find_element(By.ID, 'navbar_desktop_toolbar_new')
new_command_button.click()

# Wait for the command input field to appear
time.sleep(5)

file_path = r"C:\Users\Anusha\PyCharmMiscProject\feb05.txt.txt"
# Step 4: List of commands to execute
with open(file_path, "r") as file:
    commands = file.readlines()
# Step 4: Click on the command input field
command_input = driver.find_element(By.CLASS_NAME, "cmdPromptInput")

for cmd in commands:
    command_input.send_keys(cmd.strip())  # Remove extra spaces/newline
    command_input.send_keys(Keys.RETURN)  # Press Enter
    time.sleep(2)

time.sleep(20)
print("Process Completed ✅")
# Step 5: Close the browser after testing
driver.quit()