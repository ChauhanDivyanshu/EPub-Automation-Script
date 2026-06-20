from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import StaleElementReferenceException, TimeoutException
import time
from openpyxl import Workbook
import re
import os

# ====== SETTINGS ======
CHROME_DRIVER_PATH = r"C:\Users\divyanshu\Desktop\Automation\chromedriver-win64\chromedriver.exe"  # <-- apna path daalna h
START_URL = "https://www.hmhco.com/content/science/into_science_tx/g1/student/epub/istx23en_ese_g01u01l01_student/#cards--1_tx_ese_en_propmttr_3/"

# ====== OUTPUT FILE ======
safe_name = re.sub(r'\W+', '_', START_URL.split('/')[-1]) or "epub"
OUTPUT_XLSX = f"alt_texts_{safe_name}.xlsx"

# ====== DRIVER SETUP ======
options = webdriver.ChromeOptions()

# Use a copy of Profile 1 to avoid crash
options.add_argument(r"--user-data-dir=C:\Users\divyanshu\AppData\Local\Google\Chrome\User Data")
options.add_argument(r"--profile-directory=Profile 1")  # <-- copy of Profile 1
options.add_argument("--start-maximized")
options.add_argument("--disable-gpu")
options.add_argument("--no-sandbox")
options.headless = False  # GUI mode

service = Service(CHROME_DRIVER_PATH)
driver = webdriver.Chrome(service=service, options=options)

# ====== OPEN EPUB ======
driver.get(START_URL)
print("👉 Browser opened using Profile 1 copy. Login session should be available.")
time.sleep(5)  # initial JS load

# ====== CREATE EXCEL ======
wb = Workbook()
ws = wb.active
ws.title = "AltTexts"
ws.append(["Page_No", "Image_No", "Alt_Text"])

page = 1
while True:
    print(f"\n--- Extracting page {page} ---")

    # Retry mechanism for slow-loading content
    for attempt in range(3):
        try:
            WebDriverWait(driver, 10).until(
                EC.presence_of_all_elements_located((By.CSS_SELECTOR, "img, div[role='img']"))
            )
            elements = driver.find_elements(By.CSS_SELECTOR, "img, div[role='img']")
            if elements:
                break
            else:
                time.sleep(2)
        except (StaleElementReferenceException, TimeoutException):
            time.sleep(2)
    else:
        elements = []

    if not elements:
        print("⚠️ No images or div[role='img'] found on this page.")

    # Extract alt text
    for i, el in enumerate(elements, 1):
        alt = el.get_attribute("alt") or el.get_attribute("aria-label") or el.get_attribute("title") or el.get_attribute("data-alt") or "(No Alt Found)"
        ws.append([page, i, alt])
        print(f"{page}.{i}: alt='{alt}'")

    # Next button selectors
    next_btn = None
    selectors = [
        "button[aria-label='Next']",
        "button[aria-label='Next Page']",
        "button[aria-label='Next Card']",
        "button[title='Next']",
        "button.next",
        "div[role='button'][aria-label*='Next']"
    ]

    # Wait + retry for Next button
    for attempt in range(3):
        for sel in selectors:
            try:
                next_btn = driver.find_element(By.CSS_SELECTOR, sel)
                break
            except:
                continue
        if next_btn:
            break
        time.sleep(2)  # wait and retry

    if not next_btn:
        print("✅ No Next button found. Probably last page.")
        break

    # Scroll into view + click
    try:
        driver.execute_script("arguments[0].scrollIntoView(true);", next_btn)
        time.sleep(1)
        next_btn.click()
        time.sleep(3)  # wait for next page JS to load
        page += 1
    except Exception as e:
        print(f"⚠️ Could not click Next button: {e}")
        break

# ====== SAVE EXCEL ======
wb.save(OUTPUT_XLSX)
print(f"\n🎉 DONE! Alt texts saved in: {os.path.abspath(OUTPUT_XLSX)}")
driver.quit()
