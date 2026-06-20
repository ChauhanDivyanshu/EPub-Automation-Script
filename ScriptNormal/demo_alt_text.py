from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
import time
import csv

# Chrome Options
options = Options()
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")
options.add_argument("--disable-gpu")

# ChromeDriver Path (अपने PC पर check कर लेना)
service = Service(r"C:\Users\divyanshu\Desktop\Automation\chromedriver-win64\chromedriver.exe")

# Start browser
driver = webdriver.Chrome(service=service, options=options)

# Open your EPUB link
url = "https://hmhco.com/content/science/into_science_tx/g1/teacher/epub/istx23en_tg_g01_fm_teacher/#cards--1_tx_tg_fm/"
driver.get(url)

time.sleep(10)  # wait for content to load

data = []
page_no = 1
max_pages = 3   # केवल 3 पेज के लिए demo

while page_no <= max_pages:
    print(f"\n📖 Extracting from Page {page_no}...")

    # Find all images on current page
    images = driver.find_elements(By.TAG_NAME, "img")

    for i, img in enumerate(images, start=1):
        alt_text = img.get_attribute("alt")
        src = img.get_attribute("src")
        data.append([page_no, i, alt_text, src])
        print(f"Page {page_no} - Img {i}: ALT='{alt_text}' | SRC='{src}'")

    # Next page click
    try:
        next_btn = driver.find_element(By.CSS_SELECTOR, "button[aria-label='Next Page'], .next, [title='Next']")
        driver.execute_script("arguments[0].click();", next_btn)
        page_no += 1
        time.sleep(5)
    except:
        print("\n⚠️ Next button not found. Stopping early.")
        break

# Save results to CSV
with open("alt_text_demo.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["Page No", "Image No", "Alt Text", "Image Src"])
    writer.writerows(data)

print("\n✅ Demo extraction completed! File saved as alt_text_demo.csv")

driver.quit()
