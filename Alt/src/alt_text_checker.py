import time
import logging
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def  extract_images_recursive(driver, datafile="ebook_images.txt", wait_time=30):
    wait = WebDriverWait(driver, wait_time)

    # Remember the original tab
    original_tab = driver.current_window_handle

    # Wait for and switch to the new tab
    wait.until(EC.number_of_windows_to_be(2))
    new_tab = [tab for tab in driver.window_handles if tab != original_tab][0]
    driver.switch_to.window(new_tab)
    logging.info("Switched to new tab.")
    
    page_num = 1
    with open(datafile, "w", encoding="utf-8") as f:
        f.write("Ebook Image alt texts and src URLs\n===========================\n")

    while True:
        try:
            # Switch to iframe for current page
            iframe = wait.until(EC.presence_of_element_located((By.TAG_NAME, "iframe")))
            driver.switch_to.frame(iframe)
            logging.info(f"Switched to iframe, processing page {page_num}")

            # Extract all images in the iframe on the current page
            try:
                images = driver.find_elements(By.TAG_NAME, "img")
            except Exception as e:
                logging.error(f"Error finding images on page {page_num}: {e}")
                images = []

            with open(datafile, "a", encoding="utf-8") as f:
                f.write(f"\n--- Page {page_num} ---\n")
                if not images:
                    f.write("No images found on this page.\n")
                for img in images:
                    alt = img.get_attribute("alt") or "[No alt text]"
                    src = img.get_attribute("src")
                    f.write(f"ALT: {alt}\nSRC: {src}\n")

            # Return to main document before interacting with the Next button
            driver.switch_to.default_content()

            # Find and click the Next button (exit loop if not found)
            next_btn = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[@data-block='nextPage']")))
            next_btn.click()
            logging.info(f"Clicked Next button for page {page_num}")

            # Wait for the new page to load and be ready
            wait.until(lambda d: d.execute_script('return document.readyState') == 'complete')
            time.sleep(12)  # Optional, adjust for your site's speed

            page_num += 1

        except Exception:
            logging.info("Next button not found or not clickable. Reached end of ebook.")
            driver.switch_to.default_content()
            break

    # Close new tab and switch back to original tab
    driver.close()
    driver.switch_to.window(original_tab)
    logging.info("Closed new tab and switched back to original tab.")

# import time
# import logging
# from selenium.webdriver.common.by import By
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC
# from selenium.common.exceptions import TimeoutException, ElementClickInterceptedException
# from selenium.common.exceptions import StaleElementReferenceException


# def switch_to_new_tab(driver, timeout=20):
#     """Switch to the newly opened tab (ebook) using a handle-diff wait."""
#     wait = WebDriverWait(driver, timeout)
#     original = driver.current_window_handle  # string handle [kept for return]
#     prev = set(driver.window_handles)
#     # Wait for a brand-new handle and return it
#     new_handle = wait.until(lambda d: (diff := set(d.window_handles) - prev) and diff.pop())  # returns string handle
#     driver.switch_to.window(new_handle)
#     logging.info("Switched to ebook tab.")
#     return original, new_handle

# def extract_images_from_all_iframes_on_current_page(driver, datafile = "ebook_images.txt", page_num = 1, wait_time=30):
#     """Collect ALT and SRC for all <img> inside all iframes on the current page."""
#     # Get all iframes that are present for this page
#     wait = WebDriverWait(driver, wait_time)
    
#     iframes = wait.until(EC.presence_of_all_elements_located((By.TAG_NAME, "iframe")))
#     with open(datafile, "a", encoding="utf-8") as f:
#         f.write(f"\n--- Page {page_num} ---\n")
#     found_any = False
#     for idx, iframe in enumerate(iframes, start=1):
#         driver.switch_to.frame(iframe)
#         imgs = driver.find_elements(By.TAG_NAME, "img")
#         with open(datafile, "a", encoding="utf-8") as f:
#             if idx > 1:
#                 f.write(f"(iframe {idx})\n")
#             if not imgs:
#                 f.write("No images found in this iframe.\n")
#             for img in imgs:
#                 alt = img.get_attribute("alt") or "[No alt text]"
#                 src = img.get_attribute("src")
#                 f.write(f"ALT: {alt}\nSRC: {src}\n")
#                 found_any = True
#         driver.switch_to.default_content()
#     if not found_any:
#         with open(datafile, "a", encoding="utf-8") as f:
#             f.write("No images found on this page.\n")
            
#     try:
#         next_btn = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[@data-block='nextPage']")))
#         next_btn.click()
#     except TimeoutException:
#         pass

# def click_topbar_then_second_button(driver, wait_time=30):
#     """Click the topbar button (aria-pressed toggle), then click the second image button."""
#     # 1) Top bar opener (from screenshot attributes)
#     wait = WebDriverWait(driver, wait_time)
    
#     topbar_loc = (By.CSS_SELECTOR, 'button[data-block="Topbar-More-Button"][aria-controls="more-panel"]')
#     topbar = wait.until(EC.element_to_be_clickable(topbar_loc))
#     try:
#         topbar.click()
#     except ElementClickInterceptedException:
#         try:
#             from selenium.webdriver.common.action_chains import ActionChains
#             ActionChains(driver).move_to_element(topbar).click().perform()
#         except Exception:
#             driver.execute_script("arguments.click();", topbar)
#     # Wait for aria-pressed -> "true"
#     wait.until(EC.text_to_be_present_in_element_attribute(topbar_loc, "aria-pressed", "true"))

#     # 2) Second image button; if two present, use the second
#     second_candidates = wait.until(EC.presence_of_all_elements_located(
#         (By.CSS_SELECTOR, 'button[data-block="FixedLayoutMenu-8"].Horizontal-84')
#     ))
#     btn2 = second_candidates[1] if len(second_candidates) > 1 else second_candidates
#     # driver.execute_script("arguments.scrollIntoView({block:'center', inline:'nearest'});", btn2)
#     try:
#         wait.until(EC.element_to_be_clickable(btn2)).click()
#     except ElementClickInterceptedException:
#         try:
#             from selenium.webdriver.common.action_chains import ActionChains
#             ActionChains(driver).move_to_element(btn2).click().perform()
#         except Exception:
#             driver.execute_script("arguments.click();", btn2)

# def extract_images_recursive(driver, datafile="ebook_images.txt", wait_time=40):
#     wait = WebDriverWait(driver, wait_time)
    
    
#     topbar_loc = (By.CSS_SELECTOR, 'button[aria-controls="more-panel"]')
#     topbar = wait.until(EC.element_to_be_clickable(topbar_loc))
#     try:
#         topbar.click()
#     except ElementClickInterceptedException:
#         try:
#             from selenium.webdriver.common.action_chains import ActionChains
#             ActionChains(driver).move_to_element(topbar).click().perform()
#         except Exception:
#             driver.execute_script("arguments.click();", topbar)
#     # Wait for aria-pressed -> "true"
#     # wait.until(EC.text_to_be_present_in_element_attribute(topbar_loc, "aria-pressed", "true"))

#     # 2) Second image button; if two present, use the second
    
#     # loc = (By.XPATH, "(//div[normalize-space()='One Page']/preceding::button[@aria-pressed='false'])[1]")  # relation selector [4]

# # Option B: if aria-controls is stable (no class/data-block)
#     loc = (By.XPATH, "//button[@aria-pressed='false']")  # ARIA linkage [5]

#     btn = wait.until(EC.element_to_be_clickable(loc))  # ensure interactable [7]
#     try:
#         btn.click()
#     except ElementClickInterceptedException:
#         try:
#             ActionChains(driver).move_to_element(btn).click().perform()
#         except Exception:
#             driver.execute_script("arguments.click();", btn)

#     # Re-locate and wait for aria-pressed to become "true" (toggle confirmed)
#     def pressed(d):
#         try:
#             b = d.find_element(*loc)
#             return (b.get_attribute("aria-pressed") or "").lower() == "true"
#         except StaleElementReferenceException:
#             return False

#     wait.until(pressed)
    
#     # Switch to the newly opened ebook tab robustly
#     original_tab, ebook_tab = switch_to_new_tab(driver, timeout=wait_time)

#     # Init file
#     with open(datafile, "a", encoding="utf-8") as f:
#         f.write("Ebook Image alt texts and src URLs\n===========================\n")

#     page_num = 2  # we will start from page 2 since page 1 is done above

#     # -------- First page: extract from ALL iframes only --------
#     # Keep a reference iframe to detect page transition later
#     # first_iframe = wait.until(EC.presence_of_element_located((By.TAG_NAME, "iframe")))
#     # extract_images_from_all_iframes_on_current_page(driver, datafile, page_num, wait)
#     # driver.switch_to.default_content()

#     # # -------- Remaining pages loop --------
#     # while True:
#     #     try:
#     #         # Click the topbar toggle, then the second image button (as per screenshots)
#     #         # click_topbar_then_second_button(driver, wait)

#     #         # Optional: then click the "Next" page button if present in this UI
#     #         try:
#     #             next_btn = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[@data-block='nextPage']")))
#     #             next_btn.click()
#     #         except TimeoutException:
#     #             pass  # some flows may advance on second button alone

#     #         # Wait for the previous iframe to go stale, then a new one appears
#     #         try:
#     #             wait.until(EC.staleness_of(first_iframe))
#     #         except Exception:
#     #             pass  # tolerate if frame was already replaced
#     #         first_iframe = wait.until(EC.presence_of_element_located((By.TAG_NAME, "iframe")))

#     #         # Extract images on the newly loaded page
#     #         page_num += 1
#     #         extract_images_from_all_iframes_on_current_page(driver, datafile, page_num, wait)
#     #         driver.switch_to.default_content()

#     #         # Small settle time for heavy readers
#     #         time.sleep(1.5)
#     #     except Exception:
#     #         logging.info("Controls not found or end of ebook reached; finishing.")
#     #         driver.switch_to.default_content()
#     #         break
        
#     iframes = wait.until(EC.presence_of_all_elements_located((By.TAG_NAME, "iframe")))
#     with open(datafile, "a", encoding="utf-8") as f:
#         f.write(f"\n--- Page {page_num} ---\n")
#     found_any = False
#     for idx, iframe in enumerate(iframes, start=1):
#         driver.switch_to.frame(iframe)
#         imgs = driver.find_elements(By.TAG_NAME, "img")
#         with open(datafile, "a", encoding="utf-8") as f:
#             if idx > 1:
#                 f.write(f"(iframe {idx})\n")
#             if not imgs:
#                 f.write("No images found in this iframe.\n")
#             for img in imgs:
#                 alt = img.get_attribute("alt") or "[No alt text]"
#                 src = img.get_attribute("src")
#                 f.write(f"ALT: {alt}\nSRC: {src}\n")
#                 found_any = True
#         driver.switch_to.default_content()
#     if not found_any:
#         with open(datafile, "a", encoding="utf-8") as f:
#             f.write("No images found on this page.\n")
            
#     try:
#         next_btn = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[@data-block='nextPage']")))
#         next_btn.click()
#     except TimeoutException:
#         pass
        

#     # Close ebook tab and return
#     driver.close()
#     driver.switch_to.window(original_tab)
#     logging.info("Closed ebook tab and returned to original tab.")
    