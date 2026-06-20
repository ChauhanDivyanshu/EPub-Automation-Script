# import time
# import logging
# from selenium.webdriver.common.by import By
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC
# from selenium.common.exceptions import TimeoutException

# from openpyxl import Workbook  # pip install openpyxl
# import re

# def scrape_ebook_full_flow_with_xlsx(driver,xlsx_file="ebook_images.xlsx",wait_time=60,settle_sec=0.8):
#     """
#     Writes two outputs:
#       - TXT (optional logging details per page)
#       - XLSX with columns: S.No., Page Number, Image SRC, Alt Text
#     """
#     wait = WebDriverWait(driver, wait_time)

#     # Robust iframe locators
#     COVER_IFRAME_XPATH = "//iframe[contains(@title,'Main Page')]"
#     LEFT_IFRAME_XPATH  = "//iframe[contains(@title,'Left Page')]"
#     RIGHT_IFRAME_XPATH = "//iframe[contains(@title,'Right Page')]"

#     # Page number inside iframe:
#     PAGE_NUM_STRICT = "/html/body/div[1]/p/span"
#     # PAGE_NUM_FALLBACK_1 = "(//div[contains(@class,'PageContainer')])[1]//p/span[@title][1]"
#     # PAGE_NUM_FALLBACK_2 = "//p/span[@title][1]"

#     # Excel setup
#     wb = Workbook()                               # create workbook [openpyxl]
#     ws = wb.active                                # get active sheet [openpyxl]
#     ws.title = "Images"
#     ws.append(["S.No.", "Page Number", "Image SRC", "Alt Text"])  # header [openpyxl]
#     serial_no = 1

#     # Initialize TXT file
#     # with open(txt_file, "w", encoding="utf-8") as f:
#     #     f.write("Ebook images (ALT, SRC) with page numbers (from PageContainer -> p/span)\n===========================\n")

#     def _ready():
#         try:
#             return driver.execute_script("return document.readyState") == "complete"
#         except Exception:
#             return False

#     def _wait_dom_refresh(old_iframes):
#         """Staleness + DOM ready + presence of both iframes + settle."""
#         for old_ifr in [i for i in old_iframes if i is not None]:
#             try:
#                 WebDriverWait(driver, wait_time).until(EC.staleness_of(old_ifr))  # old DOM detached [web:304]
#             except TimeoutException:
#                 logging.info("Staleness timed out for one iframe; continuing.")  # [web:64]
#         WebDriverWait(driver, wait_time).until(lambda d: _ready())               # [web:64]
#         wait.until(EC.presence_of_element_located((By.XPATH, LEFT_IFRAME_XPATH)))   # [web:64]
#         wait.until(EC.presence_of_element_located((By.XPATH, RIGHT_IFRAME_XPATH)))  # [web:64]
#         time.sleep(settle_sec)  # small settle [web:64]

#     # def _get_page_number(wait):
#     #     """Return page number from strict PageContainer path or fallbacks."""
#     #     try:
#     #         span = wait.until(EC.presence_of_element_located((By.XPATH, PAGE_NUM_STRICT)))
#     #         value = span.get_attribute("title")# or None  # [web:574]
#     #         try:
#     #             match = re.search(r'\d+', value)
#     #             if match:
#     #                 return int(match.group())
#     #             return int(value.strip())
#     #         except Exception:
#     #             return 0
#     #     except TimeoutException:
#     #         # try:
#     #         #     span = inner_wait.until(EC.presence_of_element_located((By.XPATH, PAGE_NUM_FALLBACK_1)))
#     #         #     return span.get_attribute("title") or None  # [web:574]
#     #         # except TimeoutException:
#     #         #     try:
#     #         #         span = inner_wait.until(EC.presence_of_element_located((By.XPATH, PAGE_NUM_FALLBACK_2)))
#     #         #         return span.get_attribute("title") or None  # [web:574]
#     #         #     except TimeoutException:
#     #                 return None

#     def _append_rows(page_num,images , page_title_for_txt, side_tag):
#         # inner_wait = WebDriverWait(driver, wait_time)
#         # page_num = _get_page_number(inner_wait) #or iframe_title  # fallback to iframe title if missing
        
#         """Append to TXT and XLSX for a given page."""
#         nonlocal serial_no
#         # with open(txt_file, "a", encoding="utf-8") as f:
#         #     f.write(f"\n--- Iframe: {page_title_for_txt} | Page {page_num} ({side_tag}) ---\n")
#             # if not images:
#             #     f.write("No images found on this page.\n")
#         for im in images:
#                 alt = im.get_attribute("alt") or "[No alt text]"  # [web:574]
#                 src = im.get_attribute("src")                    # [web:574]
#                 # TXT line
#                 # f.write(f"ALT: {alt}\nSRC: {src}\nPAGE NUMBER: {page_num}\n\n")
#                 # XLSX row
#                 ws.append([serial_no, page_num, src, alt])  
#                 serial_no += 1
#                 page_num += 1

#     def _process_iframe(iframe_xpath, side_tag):
#         """Enter page iframe, get page number, gather images, write to TXT + XLSX, return iframe ref."""
#         try:
#             iframe = wait.until(EC.presence_of_element_located((By.XPATH, iframe_xpath)))  # [web:64]
#         except TimeoutException:
#             logging.info(f"{side_tag}: iframe not found; skipping.")
#             return None

#         iframe_title = iframe.get_attribute("title")# or "Unknown Iframe"  # [web:574]
#         logging.info(f"{side_tag}: switching into iframe titled '{iframe_title}'.")

#         driver.switch_to.frame(iframe)
#         inner_wait = WebDriverWait(driver, wait_time)

#         page_num = 2 #or iframe_title  # fallback to iframe title if missing
#         images = driver.find_elements(By.TAG_NAME, "img")        # [web:64]
#         _append_rows(page_num,images, iframe_title, side_tag)

#         driver.switch_to.default_content()
#         logging.info(f"{side_tag}: wrote {len(images)} image(s).")
#         return iframe

#     # Switch to new ebook tab if just opened (handle-diff)
#     try:
#         prev = set(driver.window_handles)
#         logging.info("Waiting for new ebook tab to open…")
#         new_handle = wait.until(lambda d: (diff := set(d.window_handles) - prev) and diff.pop())
#         driver.switch_to.window(new_handle)
#         logging.info("Switched to ebook tab.")
#     except Exception:
#         logging.info("Continuing in current tab.")

#     # Initial DOM ready
#     WebDriverWait(driver, wait_time).until(lambda d: _ready())
#     logging.info("Initial document ready.")

#     # Cover page (main page iframe)
#     try:
#         cover_iframe = wait.until(EC.presence_of_element_located((By.XPATH, COVER_IFRAME_XPATH)))
#     except TimeoutException:
#         cover_iframe = wait.until(EC.presence_of_element_located((By.TAG_NAME, "iframe")))
#     cover_title = cover_iframe.get_attribute("title") or "main page"
#     logging.info(f"Cover: switching into iframe titled '{cover_title}'.")

#     driver.switch_to.frame(cover_iframe)
#     cover_imgs = driver.find_elements(By.TAG_NAME, "img")
#     # For cover, page number = "1"
#     # page_num = 1
#     _append_rows("1", cover_imgs, cover_title, "Cover")
#     driver.switch_to.default_content()
#     logging.info(f"Cover: wrote {len(cover_imgs)} image(s) for page=1.")

#     page_num += 1
#     # Go to first spread and sync
#     try:
#         next_btn = wait.until(EC.element_to_be_clickable((
#             By.XPATH, "//button[@data-block='nextPage' or @aria-label='Next' or .//span[normalize-space()='Next']]"
#         )))
#         next_btn.click()
#         logging.info("Clicked Next to first spread; waiting for refresh.")
#         _wait_dom_refresh([cover_iframe])
#     except TimeoutException:
#         logging.info("No spreads after cover; saving Excel now.")

#     # Loop spreads
#     while True:
#         try:
#             left_ifr  = _process_iframe(LEFT_IFRAME_XPATH,  "Left Page")
#             right_ifr = _process_iframe(RIGHT_IFRAME_XPATH, "Right Page")

#             next_btn = wait.until(EC.element_to_be_clickable((
#                 By.XPATH, "//button[@data-block='nextPage' or @aria-label='Next' or .//span[normalize-space()='Next']]"
#             )))
#             next_btn.click()
#             logging.info("Clicked Next; waiting for next spread.")
#             _wait_dom_refresh([left_ifr, right_ifr])

#         except TimeoutException:
#             logging.info("Reached end of ebook or next spread unavailable; finishing.")
#             break
#         except Exception as e:
#             logging.error(f"Unexpected error during spread processing: {e}", exc_info=True)
#             break

#     # Save Excel
#     logging.info(f"Saving Excel workbook to '{xlsx_file}'.")
#     wb.save(xlsx_file)  # save workbook [web:705]
#     logging.info("Excel saved successfully.")


import time
import logging
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

from openpyxl import Workbook  # pip install openpyxl
import re


def scrape_ebook_full_flow_with_xlsx(driver, xlsx_file="ebook_images.xlsx", wait_time=300, settle_sec=0.8):
    """
    Writes an XLSX with columns: S.No., Page Number, Image SRC, Alt Text.
    Page numbering:
      Cover (Main Page iframe) = 1
      Then increment: Left Page = 2, Right Page = 3, next spread Left Page = 4, Right Page = 5, etc.
    """
    wait = WebDriverWait(driver, wait_time)

    COVER_IFRAME_XPATH = "//iframe[contains(@title,'Main Page')]"
    LEFT_IFRAME_XPATH = "//iframe[contains(@title,'Left Page')]"
    RIGHT_IFRAME_XPATH = "//iframe[contains(@title,'Right Page')]"

    # PAGE_NUM_STRICT = "/html/body/div[1]/p/span"

    wb = Workbook()
    ws = wb.active
    ws.title = "Images"
    ws.append(["S.No.", "Page Number", "Image SRC", "Alt Text"])
    serial_no = 1
    page_number = 1  # Start with 1 for cover page

    def _ready():
        try:
            return driver.execute_script("return document.readyState") == "complete"
        except Exception:
            return False

    def _wait_dom_refresh(old_iframes):
        for old_ifr in [i for i in old_iframes if i is not None]:
            try:
                WebDriverWait(driver, wait_time).until(EC.staleness_of(old_ifr))
            except TimeoutException:
                logging.info("Staleness timed out for one iframe; continuing.")
        WebDriverWait(driver, wait_time).until(lambda d: _ready())
        wait.until(EC.presence_of_element_located((By.XPATH, LEFT_IFRAME_XPATH)))
        wait.until(EC.presence_of_element_located((By.XPATH, RIGHT_IFRAME_XPATH)))
        time.sleep(settle_sec)

    def _append_rows(curr_page_num, images, side_tag):
        nonlocal serial_no
        if not images:
            # No images case: write a row indicating no images on this page
            ws.append([serial_no, curr_page_num, "No images found on this page", "No images found on this page"])
            serial_no += 1
            logging.info(f"{side_tag}: No images found, wrote placeholder row for page {curr_page_num}.")
    
        for img in images:
            alt = img.get_attribute("alt") or "[No alt text]"
            src = img.get_attribute("src")
            ws.append([serial_no, curr_page_num, src, alt])
            serial_no += 1

    def _process_iframe(iframe_xpath, side_tag, curr_page_num):
        try:
            iframe = wait.until(EC.presence_of_element_located((By.XPATH, iframe_xpath)))
        except TimeoutException:
            logging.info(f"{side_tag}: iframe not found; skipping.")
            return None

        logging.info(f"{side_tag}: switching into iframe.")

        driver.switch_to.frame(iframe)
        images = driver.find_elements(By.TAG_NAME, "img")
        _append_rows(curr_page_num, images, side_tag)
        driver.switch_to.default_content()
        logging.info(f"{side_tag}: wrote {len(images)} images for page number {curr_page_num}.")
        return iframe

    try:
        prev_handles = set(driver.window_handles)
        logging.info("Waiting for new ebook tab to open…")
        new_handle = wait.until(lambda d: (diff := set(d.window_handles) - prev_handles) and diff.pop())
        driver.switch_to.window(new_handle)
        logging.info("Switched to ebook tab.")
    except Exception:
        logging.info("Continuing in current tab.")

    WebDriverWait(driver, wait_time).until(lambda d: _ready())
    logging.info("Initial document ready.")

    # Cover page processing
    try:
        cover_iframe = wait.until(EC.presence_of_element_located((By.XPATH, COVER_IFRAME_XPATH)))
    except TimeoutException:
        cover_iframe = wait.until(EC.presence_of_element_located((By.TAG_NAME, "iframe")))

    driver.switch_to.frame(cover_iframe)
    cover_imgs = driver.find_elements(By.TAG_NAME, "img")
    _append_rows(page_number, cover_imgs, "Cover")
    driver.switch_to.default_content()
    logging.info(f"Cover: wrote {len(cover_imgs)} images for page number {page_number}.")
    logging.info(f"Page number assigned: {page_number} (Cover)")

    # Increment after cover
    page_number += 1

    try:
        next_btn = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[@data-block='nextPage' or @aria-label='Next' or .//span[normalize-space()='Next']]")))
        next_btn.click()
        logging.info("Clicked Next to first spread; waiting for refresh.")
        _wait_dom_refresh([cover_iframe])
    except TimeoutException:
        logging.info("No spreads after cover; saving Excel now.")

    # Loop through spreads, increment page_number for left and right pages per spread
    while True:
        try:
            left_iframe = _process_iframe(LEFT_IFRAME_XPATH, "Left Page", page_number)
            logging.info(f"Page number assigned: {page_number} (Left Page)")
            page_number += 1  # Increment after left page

            right_iframe = _process_iframe(RIGHT_IFRAME_XPATH, "Right Page", page_number)
            logging.info(f"Page number assigned: {page_number} (Right Page)")
            page_number += 1  # Increment after right page

            next_btn = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[@data-block='nextPage' or @aria-label='Next' or .//span[normalize-space()='Next']]")))
            next_btn.click()
            logging.info("Clicked Next; waiting for next spread.")
            _wait_dom_refresh([left_iframe, right_iframe])

        except TimeoutException:
            logging.info("Reached end of ebook or next spread unavailable; finishing.")
            break
        except Exception as e:
            logging.error(f"Unexpected error during spread processing: {e}", exc_info=True)
            break

    logging.info(f"Saving Excel workbook to '{xlsx_file}'.")
    wb.save(xlsx_file)
    logging.info("Excel saved successfully.")
    # Close the current tab
    driver.close()
    logging.info("Closed the current tab.")

    # Optionally switch back to main/original window if needed
    if driver.window_handles:
        driver.switch_to.window(driver.window_handles[0])
        logging.info("Switched back to main/original window.")
