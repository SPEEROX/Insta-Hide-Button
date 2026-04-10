from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
import time

# Path to Brave and ChromeDriver
brave_path = r"C:\Program Files\BraveSoftware\Brave-Browser\Application\brave.exe"
chromedriver_path = r"C:\Users\rudra\Downloads\Brave\chromedriver-win64\chromedriver.exe"

# Setup options
options = Options()
options.binary_location = brave_path

# Initialize WebDriver
service = Service(chromedriver_path)
driver = webdriver.Chrome(service=service, options=options)

# open instagram
driver.get("https://www.instagram.com/accounts/hide_story_and_live_from/?hl=en")

print("Login manually then press ENTER here...")
input()

time.sleep(5)

# scroll to load all users
last_height = driver.execute_script("return document.body.scrollHeight")

while True:
    driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
    time.sleep(2)

    new_height = driver.execute_script("return document.body.scrollHeight")
    if new_height == last_height:
        break
    last_height = new_height

print("Finished scrolling")

# find all toggle buttons
buttons = driver.find_elements(By.XPATH, '//div[@role="button" and @aria-label="Toggle checkbox"]')

print(f"Found {len(buttons)} users")

# click each
for b in buttons:
    try:
        driver.execute_script("arguments[0].click();", b)
        time.sleep(0.2)
    except:
        pass

print("All followers hidden from story")