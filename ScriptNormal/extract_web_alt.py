import time
import pandas as pd
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By

# === CONFIG ===
EPUB_URL = "https://www.hmhco.com/content/science/into_science_tx/g1/teacher/epub/istx23en_tg_g01_fm_teacher/"
OUTPUT_FILE = "web_alt_results.csv"
CHROME_DRIVER_PATH = "chromedriver.exe"  # path to your ChromeDriver

def extract_alt_from_web():
    # Launch browser
    service = Service(r"C:\Users\divyanshu\Desktop\Automation\chromedriver.exe")
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")
    driver = webdriver.Chrome(service=service, options=options)

    # Open EPUB link
    driver.get(EPUB_URL)
    time.sleep(5)  # wait for page to load completely

    # Get all images
    images = driver.find_elements(By.TAG_NAME, "img")

    data = []
    for img in images:
        src = img.get_attribute("src")
        alt = img.get_attribute("alt")
        data.append({"src": src, "alt": alt})

    driver.quit()

    # Save to CSV
    df = pd.DataFrame(data)
    df.to_csv(OUTPUT_FILE, index=False, encoding="utf-8")
    print(f"✅ Extracted {len(data)} images. Results saved in {OUTPUT_FILE}")

if __name__ == "__main__":
    extract_alt_from_web()
