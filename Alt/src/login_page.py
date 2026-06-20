import logging
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.action_chains import ActionChains
from selenium.common.exceptions import ElementClickInterceptedException
from selenium.common.exceptions import StaleElementReferenceException

from dotenv import load_dotenv
import os

load_dotenv(dotenv_path="resource/.env")  # Load environment variables from .env

def wait_until_enabled(driver, locator, wait_time=10):
    wait = WebDriverWait(driver, wait_time)
    wait.until(lambda d: d.find_element(*locator).is_enabled())

def select_location(driver, wait_time=10):
    wait = WebDriverWait(driver, wait_time)
    try:
        logging.info("Selecting location - Country, State, District.")

        country_name = os.environ.get("COUNTRY")
        state_name = os.environ.get("STATE")
        district_name = os.environ.get("DISTRICT")

        if not all([country_name, state_name, district_name]):
            raise Exception("Country, State, or District not set in environment variables.")

        # Country autocomplete dropdown and wait for menu expansion
        country_input = wait.until(EC.element_to_be_clickable((By.ID, "1val-autocomplete")))
        country_input.click()
        time.sleep(1)
        wait.until(lambda d: country_input.get_attribute("aria-expanded") == "true")
        country_option = wait.until(EC.element_to_be_clickable((By.XPATH, f"//li[contains(text(),'{country_name}')]")))
        country_option.click()
        logging.info(f"Selected Country: {country_name}.")

        # State autocomplete dropdown
        state_input = wait.until(EC.element_to_be_clickable((By.ID, "2val-autocomplete")))
        state_input.click()
        time.sleep(1)
        wait.until(lambda d: state_input.get_attribute("aria-expanded") == "true")
        state_option = wait.until(EC.element_to_be_clickable((By.XPATH, f"//li[contains(text(),'{state_name}')]")))
        state_option.click()
        logging.info(f"Selected State: {state_name}.")

        # District autocomplete dropdown
        district_input = wait.until(EC.element_to_be_clickable((By.ID, "3val-autocomplete")))
        district_input.click()
        district_input.clear()
        district_input.send_keys(district_name)
        time.sleep(1)

        # Continue button click
        continue_locator = (By.XPATH, "//input[@type='submit'] | //button[contains(text(), 'Continue') or contains(text(), 'Next')]")
        wait.until(EC.element_to_be_clickable(continue_locator))
        wait_until_enabled(driver, continue_locator, wait_time)
        continue_button = driver.find_element(*continue_locator)
        continue_button.click()
        logging.info("Clicked continue to proceed to login page.")

    except (TimeoutException, NoSuchElementException) as e:
        logging.error(f"Error selecting location: {e}")
        raise

def login(driver, wait_time=30):
    wait = WebDriverWait(driver, wait_time)
    wait.until(EC.presence_of_element_located((By.ID, "signin-widget")))
    try:
        logging.info("Waiting for login page to load fully...")

        # Wait for username input to be present and visible
        user_input = wait.until(EC.visibility_of_element_located(
            (By.XPATH, "//input[@name='identifier' or @type='text' or contains(@id, 'input28')]")
        ))
        logging.info("Login page loaded. Starting login process.")

        # Load username and password from environment variables
        username = os.environ.get("HMH_USERNAME")
        password = os.environ.get("HMH_PASSWORD")

        if not username or not password:
            raise Exception("Missing HMH_USERNAME or HMH_PASSWORD in environment")

        # Enter username
        user_input.clear()
        user_input.send_keys(username)
        logging.info("Entered username.")

        # Wait for password input to be present and visible
        pass_input = wait.until(EC.visibility_of_element_located(
            (By.XPATH, "//input[@type='password' or @name='credentials.passcode' or contains(@id, 'input36')]")
        ))

        # Enter password
        pass_input.clear()
        pass_input.send_keys(password)
        logging.info("Entered password.")

        # Wait for and click the login button
        login_locator = (By.XPATH, "//input[@type='submit']")
        wait.until(EC.element_to_be_clickable(login_locator))
        login_button = driver.find_element(*login_locator)
        login_button.click()
        logging.info("Clicked login button. Login process completed.")

    except Exception as e:
        logging.error(f"Error during login: {e}")
        raise

def wait_for_post_login_page(driver, wait_time=40):
    wait = WebDriverWait(driver, wait_time)
    try:
        logging.info("Post-login page loaded successfully.")
    except TimeoutException:
        logging.error("Post-login page did not load within the expected time.")
        raise
    
def click_discover_link(driver, wait_time=50):
    wait = WebDriverWait(driver, wait_time)
    try:
        discover_link = wait.until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "a[data-test-id='my-products']"))
        )
        discover_link.click()
        logging.info("Clicked on the products link in the navigation bar.")
    except TimeoutException:
        logging.error("products link was not found or clickable within the time limit.")
        raise

def select_grade(driver, wait_time=80):
    wait = WebDriverWait(driver, wait_time)
    grade_name = os.getenv("GRADE_NAME")  # e.g., "HMH Into Reading Texas v2 Grade 04"
    expected_src = os.getenv("EXPECTED_IMG_SRC")  # e.g., "https://example.com/image.png"
    expected_src_contains = None  # e.g., "image_part.png"
    if not grade_name:
        raise Exception("GRADE_NAME not set in environment variables")

    try:
        
        def open_menu():
            # Click opener and wait for the list to be visible
            opener = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "button[data-testid='discoverProductDropdown']")))
            opener.click()
            logging.info("Clicked the program dropdown button.")
            return wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "ul.MuiList-root.MuiList-padding.MuiMenu-list")))
        
        # Ensure header image element is present for src checks
        img_loc = (By.CSS_SELECTOR, "img.tss-3nz8vl-productImage")
        img = wait.until(EC.visibility_of_element_located(img_loc))
        logging.info(f"Header image element located for grade selection verification. {img.get_attribute('src')}")
        
        # ===== PRE-CHECK: already on desired grade? =====
        current_src = img.get_attribute("src") #or ""
        logging.info(f"Header image element located for grade selection verification. {current_src}")  # pre-check log

        # ===== PRE-CHECK: already on desired grade? =====
        if (expected_src and current_src == expected_src) or \
           (expected_src_contains and expected_src_contains in current_src):
            logging.info(f"Header already shows desired program; skipping selection loop. src: {current_src}")
            return {"index": None, "grade": grade_name, "matched_src": current_src, "skipped_selection": True}
        # ===== PRE-CHECK: already on desired grade? =====
        

        # Open the menu initially
        ul = open_menu()
        
        def collect_items(current_ul):
            xpath = (f".//li[contains(@aria-label, '{grade_name}')]")
            logging.info(f"Collecting items with XPath: {xpath}")
            return current_ul.find_elements(By.XPATH, xpath)
        
        idx = 0
        while True:
            items = collect_items(ul)  # fresh references every loop
            if idx >= len(items):
                raise TimeoutException(f"No duplicate matched the expected image src for {grade_name!r}")
            li = items[idx]
            logging.info(f"Evaluating item {idx + 1}/{len(items)}: {li.get_attribute('aria-label')}")

            # 1) Hover-first preview (keeps menu open on many UIs)
            try:
                ActionChains(driver).move_to_element(li).perform()
            except Exception:
                pass

            prev_src = img.get_attribute("src") #or ""
            try:
                WebDriverWait(driver, 3).until(lambda d: (s := img.get_attribute("src")) and s != prev_src)
            except TimeoutException:
                # Hover did not change image; will try clicking below
                pass
            
            current_src = img.get_attribute("src") #or ""
            if (expected_src and current_src == expected_src) or \
            (expected_src_contains and expected_src_contains in current_src):
                # Confirm selection by clicking the matching item
                try:
                    WebDriverWait(driver, wait_time).until(lambda d: li.is_displayed() and li.is_enabled())
                    li.click()
                except StaleElementReferenceException:
                    # Reopen and click again by re-locating the same index
                    ul = open_menu()
                    items = collect_items(ul)
                    WebDriverWait(driver, wait_time).until(lambda d: items[idx].is_displayed() and items[idx].is_enabled())
                    items[idx].click()
                return {"index": idx + 1, "grade": grade_name, "matched_src": current_src}

            # 2) Click candidate (may close the menu), verify, then continue
            try:
                WebDriverWait(driver, wait_time).until(lambda d: li.is_displayed() and li.is_enabled())
                li.click()
                
            except StaleElementReferenceException:
                # If DOM changed mid-flight, reopen and retry click once
                ul = open_menu()
                items = collect_items(ul)
                li = items[idx]
                WebDriverWait(driver, wait_time).until(lambda d: li.is_displayed() and li.is_enabled())
                li.click()

            # Wait for header image to update after click
            prev_src = img.get_attribute("src") #or ""
            try:
                WebDriverWait(driver, wait_time).until(lambda d: (s := img.get_attribute("src")) and s != prev_src)
            except TimeoutException:
                pass

            current_src = img.get_attribute("src") #or ""
            if (expected_src and current_src == expected_src) or \
            (expected_src_contains and expected_src_contains in current_src):
                logging.info(f"Selected grade: {grade_name} with image src: {current_src}")
                return {"index": idx + 1, "grade": grade_name, "matched_src": current_src}

            # Not a match → reopen menu and advance index
            ul = open_menu()
            idx += 1
        
    except Exception as e:
        logging.error(f"Error selecting grade '{grade_name}': {e}")
        raise
    