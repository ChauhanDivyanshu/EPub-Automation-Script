import logging
import os
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

from config import URL, WAIT_TIME
from web_driver import get_webdriver
from login_page import login, select_location,wait_for_post_login_page, click_discover_link,select_grade
from sub_grade import run_subgrade_and_resources_flow
from faster_xlsx import scrape_ebook_full_flow_with_xlsx as scrape_ebook_full
from file_comparision import compare_alttext_pageno_cross_strict
from pathlib import Path

def setup_logging():
    os.makedirs("logs", exist_ok=True)
    logging.basicConfig(
        filename="logs/automation.log",
        filemode='a',
        level=logging.INFO,
        format="[%(asctime)s] %(levelname)s - %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S"
    )


def main():
    setup_logging()
    logging.info("Automation script started.")

    driver = None
    try:
        driver = get_webdriver(headless=False)
        driver.get(URL)
        logging.info(f"Navigated to {URL}")

        # Select country, state, district before login
        select_location(driver)
        logging.info("Location selected: Country, State, District.")

        # Login to the site with username and password
        login(driver)
        logging.info("Login successful.")

        # Wait for post-login page load to ensure fully loaded before next steps
        wait_for_post_login_page(driver)
        logging.info("Post-login page loaded.")
        
        click_discover_link(driver)
        logging.info("Navigated to MyProducts page.")
        wait = WebDriverWait(driver, 30)
        wait.until(EC.url_contains("/ui/products"))
        # wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "div.discover-page-container")))

        select_grade(driver)
        logging.info("Grade selected and associated page loaded.") 
        wait = WebDriverWait(driver, 30)
        
        
        run_subgrade_and_resources_flow(driver)
        logging.info("Sub-grade and resources flow completed.")
        
        # Start alt text extraction and report generation
        scrape_ebook_full(driver)
        logging.info("Alt text checking completed.")     
        
        base_dir = Path(__file__).parent   # folder where script lives
        output_path = base_dir / 'comparison_result.xlsx'
        input_path = base_dir / 'Book1.xlsx'
        generated_path = base_dir / 'ebook_images.xlsx'

        compare_alttext_pageno_cross_strict(output_path, input_path, generated_path)
        logging.info("Excel files compared and results saved.")

        # input("Grade selected and page visible. Press Enter to finish...")
    except TimeoutException as te:
        logging.error("Timeout waiting for page elements: " + str(te))
    except Exception as e:
        logging.error(f"Unexpected error: {e}")
    finally:
        if driver:
            driver.quit()
        logging.info("Browser closed. Automation script ended.")


if __name__ == "__main__":
    main()
