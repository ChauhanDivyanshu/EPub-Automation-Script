# from selenium import webdriver
# from selenium.webdriver.chrome.service import Service as ChromeService
# from webdriver_manager.chrome import ChromeDriverManager
# from selenium.webdriver.common.by import By

# # Setup Chrome driver
# driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))

# # Open the webpage URL
# # url = input("Enter the webpage URL: ")
# driver.get("")

# # Find all image elements
# images = driver.find_elements(By.TAG_NAME, 'img')

# # Loop and print alt text with serial number
# for i, img in enumerate(images, start=1):
#     alt_text = img.get_attribute('alt')
#     print(f"{i}. {alt_text}")

# # Close the driver
# driver.quit()


# -----Extra code-----

import requests
from bs4 import BeautifulSoup


