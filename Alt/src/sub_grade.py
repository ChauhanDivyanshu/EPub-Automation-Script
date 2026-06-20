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



def run_subgrade_and_resources_flow(driver, wait_time=40):
    subgrade_name = os.getenv("SUB_GRADE_NAME")  # e.g., "HMH Into Reading Texas v2 Grade 04"

    wait = WebDriverWait(driver, wait_time)

    # 1) Open second-level dropdown and wait for aria-expanded -> true
    trigger = wait.until(EC.element_to_be_clickable((By.ID, "second-level-dropdown")))
    if trigger.get_attribute("aria-expanded") != "true":
        trigger.click()
    wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "div#second-level-dropdown[role='button'][aria-expanded='true']")))

        # 2) Wait for listbox and choose option by text
    listbox = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "ul[role='listbox']")))
    try:
            # Preferred: by exact visible text
        option = listbox.find_element(By.XPATH, f".//li[@role='option' and normalize-space()='{subgrade_name}']")
    except Exception:
            # Fallback: first option
        option = listbox.find_element(By.CSS_SELECTOR, "li[role='option']")
    wait.until(EC.element_to_be_clickable(option)).click()
        
        # 3) Confirm it collapsed
    wait.until(EC.presence_of_element_located(
            (By.CSS_SELECTOR, "div#second-level-dropdown[role='button'][aria-expanded='false']"))
    )

    logging.info(f"Selected sub-grade: {subgrade_name}")
        
    wait.until(EC.visibility_of_element_located((By.XPATH, f"//*[contains(text(), '{subgrade_name}')]")))
    logging.info(f"Page loaded for selected subgrade: {subgrade_name}")
        # --------------------------------------------------------------------
        # END EXTRA CODE FOR SUBGRADE SELECTION (End here)
        # --------------------------------------------------------------------
        
    time.sleep(2.5)  # Allow time for any dynamic content to load
        
        # ---------------------------------
        # code for Overview collapse button
        # ---------------------------------
    locator = (By.CSS_SELECTOR, "button[data-testid='node-toggle-button']")

        # Wait until clickable, then bring into view
    btn = wait.until(EC.element_to_be_clickable(locator))

        # Try normal click, then hover+click, then JS click as fallbacks
    try:
        btn.click()
    except ElementClickInterceptedException:
        try:
            ActionChains(driver).move_to_element(btn).click().perform()
        except Exception:
            driver.execute_script("arguments.click();", btn)

        # Wait for aria-expanded to toggle (false -> true or true -> false)
    def toggled(d):
        try:
            el = d.find_element(*locator)
                # If it was 'false' before click, we wait until it's 'true', and vice versa
                # Simplest: just ensure the attribute changed within the wait window
            return el.get_attribute("aria-expanded") in ("true", "false")
        except Exception:
            return True

    wait.until(toggled)
        
    logging.info("Toggled the Overview section.")
        
        # ---------------------------------
        # code for Overview collapse button
        # ---------------------------------
        
    time.sleep(2.5)  # Allow time for any dynamic content to load
        
        
        # ****************
        #subcode button

    locator2 = (By.XPATH, "//button[.//span[normalize-space()='Student Resources']]")
        # logging.info("find span text (Student Resources) button.")
        # Wait until clickable, then bring into view
    btn2 = wait.until(EC.element_to_be_clickable(locator2))
        

    # Try normal click, then hover+click, then JS click as fallbacks
    try:
        btn2.click()
        logging.info("button clicked (Student Resources).")
    except ElementClickInterceptedException:
        try:
            ActionChains(driver).move_to_element(btn2).click().perform()
        except Exception:
            driver.execute_script("arguments.click();", btn2)

        
    group_xpath = "(//ul[@role='group'])[last()]"
    group = wait.until(EC.visibility_of_element_located((By.XPATH, group_xpath)))

        # 2) Build an XPath that finds the button whose child <span> has the exact text
    btn_xpath = f"{group_xpath}//button[.//span[normalize-space()='Math Library']]"

        # 3) Wait until clickable, scroll into view, and click with safe fallbacks
    btn3 = wait.until(EC.element_to_be_clickable((By.XPATH, btn_xpath)))
        # driver.execute_script("arguments.scrollIntoView({block:'center', inline:'nearest'});", btn)
    try:
        btn3.click()
    except ElementClickInterceptedException:
        try:
            ActionChains(driver).move_to_element(btn3).click().perform()
        except Exception:
            driver.execute_script("arguments.click();", btn3)
                
        
    locator4 = (By.CSS_SELECTOR, 'button[data-testid="button-ebook"][aria-label*="Student Activity Book"]') # Book Name in aria-label
    logging.info("find span text (Student Activity Book) button.")
    btn4 = wait.until(EC.element_to_be_clickable(locator4)) 
    btn4.click()
    logging.info("button clicked (Student Activity Book).")
        
        #subcode button
        # ****************
