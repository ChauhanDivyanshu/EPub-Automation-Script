# src/web_driver.py

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
import logging

def get_webdriver(headless=False):
    try:
        chrome_options = Options()
        if headless:
            chrome_options.add_argument("--headless")
        chrome_options.add_argument("--window-size=1920,1080")  # Optional: set window size
        
        service = Service(ChromeDriverManager().install())  # Automatically download driver
        driver = webdriver.Chrome(service=service, options=chrome_options)
        
        logging.info("Chrome WebDriver initiated successfully.")
        return driver
    except Exception as e:
        logging.error(f"Failed to initialize Chrome WebDriver: {e}")
        raise
