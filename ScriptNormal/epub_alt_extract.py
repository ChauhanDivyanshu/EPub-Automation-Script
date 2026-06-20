from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
import time

chrome_driver_path = r"C:\Users\divyanshu\Desktop\Automation\chromedriver-win64\chromedriver.exe"

service = Service(chrome_driver_path)
options = Options()

# Profile settings
options.add_argument(r"--user-data-dir=C:\Users\divyanshu\AppData\Local\Google\Chrome\User Data")
options.add_argument(r"--profile-directory=Default")

# Extra flags to avoid DevToolsActivePort error
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")
options.add_argument("--remote-debugging-port=9222")
options.add_argument("--disable-gpu")
options.add_argument("--disable-software-rasterizer")

# Chrome ka exact path
options.binary_location = r"C:\Program Files\Google\Chrome\Application\chrome.exe"

driver = webdriver.Chrome(service=service, options=options)
driver.get("https://www.google.com")
time.sleep(5)
driver.quit()
