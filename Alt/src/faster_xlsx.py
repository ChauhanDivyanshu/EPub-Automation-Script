# import logging
# from selenium.webdriver.common.by import By
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC
# from selenium.common.exceptions import TimeoutException
# from openpyxl import Workbook

# def scrape_ebook_full_flow_with_xlsx(driver, xlsx_file="ebook_images.xlsx", wait_time=300, settle_sec=0.8):

#     wait = WebDriverWait(driver, wait_time)
#     COVER_IFRAME_XPATH = "//iframe[contains(@title,'Main Page')]"
#     LEFT_IFRAME_XPATH = "//iframe[contains(@title,'Left Page')]"
#     RIGHT_IFRAME_XPATH = "//iframe[contains(@title,'Right Page')]"

#     wb = Workbook()
#     ws = wb.active
#     ws.title = "Images"
#     ws.append(["S.No.", "Page Number", "Image SRC", "Alt Text"])
#     serial_no = 1
#     page_number = 1  # incremented if page label not found

#     def _ready():
#         try:
#             return driver.execute_script("return document.readyState") == "complete"
#         except Exception:
#             return False

#     def _wait_dom_refresh(old_iframes):
#         for old_ifr in [i for i in old_iframes if i is not None]:
#             try:
#                 WebDriverWait(driver, wait_time).until(EC.staleness_of(old_ifr))
#             except TimeoutException:
#                 logging.info("Staleness timed out for one iframe; continuing.")
#         WebDriverWait(driver, wait_time).until(lambda d: _ready())
#         wait.until(EC.presence_of_element_located((By.XPATH, LEFT_IFRAME_XPATH)))
#         wait.until(EC.presence_of_element_located((By.XPATH, RIGHT_IFRAME_XPATH)))
#         # wait_time.sleep(settle_sec)

#     def _append_rows(curr_page_num, images, side_tag):
#         nonlocal serial_no
#         # if not images:
#         #     ws.append([serial_no, curr_page_num, "No images found on this page", "No images found on this page"])
#         #     serial_no += 1
#         #     logging.info(f"{side_tag}: No images found, wrote placeholder row for page {curr_page_num}.")
#         # else:
#         for img in images:
#                 alt = img.get_attribute("alt") #or "[No alt text]"
#                 if alt:  # only proceed if alt text is not empty or None
#                     src = img.get_attribute("src")
#                     ws.append([serial_no, curr_page_num, src, alt])
#                     serial_no += 1

#     # def _get_pagenum_from_tag():
#     #     # Patterns for distinguishing classes; add to this list as needed
#     #     patterns = ["p.s1.f2.fs6","p.s1.f2.fs11","p.s1.x2.fs6.f0","p.s1.f1.fs9"]  # Expand as needed

#     #     try:
#     #         footer = driver.find_element(By.TAG_NAME, "footer")
#     #     except Exception:
#     #         logging.info("No <footer> tag found.")
#     #         return None

#     #     # Look for matching <p> tags inside the footer
#     #     for pattern in patterns:
#     #         try:
#     #             # Find all <p> with the pattern in their class attribute inside footer
#     #             p_tags = footer.find_elements(By.CSS_SELECTOR, f"{pattern}")
#     #             for p_tag in p_tags:
#     #                 try:
#     #                     # Prefer text inside a <span class="hidden">, fallback to the direct text
#     #                     span = p_tag.find_element(By.CSS_SELECTOR, "span[aria-hidden='true']")
#     #                     label = span.text.strip()
#     #                 except Exception:
#     #                     label = p_tag.text.strip()
#     #                 if label:
#     #                     logging.info(f"Found page label '{label}' from footer using pattern '{pattern}'")
#     #                     return label
#     #         except Exception:
#     #             continue

#     #     logging.info("No page number found in <footer> using patterns.")
#     #     return None
    
    
#     def _get_pagenum_from_tag():
#         patterns = [
#             #"p.s1.f2.fs6",  # grade 5
#             "p.s1.f2.fs11", # grade 5 and 6 (both)
#             "p.s1.x2.fs6.f0",
#             "p.s1.f1.fs9 > span"
#         ]  # Expand as needed 

#         try:
#             footer = driver.find_element(By.TAG_NAME, "footer")
#         except Exception:
#             logging.info("No <footer> tag found.")
#             return None

#         for pattern in patterns:
#             try:
#                 p_tags = footer.find_elements(By.CSS_SELECTOR, pattern)
#                 for p_tag in p_tags:
#                     label = None
#                     # 1. Try <span aria-hidden="true">
#                     try:
#                         span = p_tag.find_element(By.CSS_SELECTOR, "span[aria-hidden='true']")
#                         label = span.text.strip()
#                         if label:
#                             logging.info(f"Page label from span[aria-hidden]: '{label}' '({pattern})'")
#                             return label
#                     except Exception:
#                         pass
#                     # 3. Try any <span> (e.g., <span class="f2 fs6">42</span>)
#                     try:
#                         span = p_tag.find_element(By.CSS_SELECTOR, "span")
#                         label = span.text.strip()
#                         if label:
#                             logging.info(f"Page label from generic <span>: '{label}' '({pattern})'")
#                             return label
#                     except Exception:
#                         pass
#                     # 4. Fallback: the <p> text itself
#                     label = p_tag.text.strip()
#                     if label:
#                         logging.info(f"Page label from <p>: '{label}' '({pattern})'")
#                         return label
#             except Exception:
#                 continue

#         logging.info("No page number found in <footer> using patterns.")
#         return None


#     def _process_iframe(iframe_xpath, side_tag, fallback_page_num):
#         try:
#             iframe = wait.until(EC.presence_of_element_located((By.XPATH, iframe_xpath)))
#         except TimeoutException:
#             logging.info(f"{side_tag}: iframe not found; skipping.")
#             return None, fallback_page_num

#         logging.info(f"{side_tag}: switching into iframe.")
#         driver.switch_to.frame(iframe)

#         custom_page_num = _get_pagenum_from_tag()
#         used_pageno = custom_page_num if custom_page_num is not None else fallback_page_num

#         images = driver.find_elements(By.TAG_NAME, "img")
#         _append_rows(used_pageno, images, side_tag)
#         driver.switch_to.default_content()
#         logging.info(f"{side_tag}: wrote {len(images)} images for page number {used_pageno}.")
#         return iframe, used_pageno

#     # Switch window, initial load, cover page logic (same as before)
#     try:
#         prev_handles = set(driver.window_handles)
#         logging.info("Waiting for new ebook tab to open…")
#         new_handle = wait.until(lambda d: (diff := set(d.window_handles) - prev_handles) and diff.pop())
#         driver.switch_to.window(new_handle)
#         logging.info("Switched to ebook tab.")
#     except Exception:
#         logging.info("Continuing in current tab.")

#     WebDriverWait(driver, wait_time).until(lambda d: _ready())
#     logging.info("Initial document ready.")

#     try:
#         cover_iframe = wait.until(EC.presence_of_element_located((By.XPATH, COVER_IFRAME_XPATH)))
#     except TimeoutException:
#         cover_iframe = wait.until(EC.presence_of_element_located((By.TAG_NAME, "iframe")))

#     driver.switch_to.frame(cover_iframe)
#     cover_imgs = driver.find_elements(By.TAG_NAME, "img")
#     # For cover, prefer tag if present, else 1
#     custom_cover_label = _get_pagenum_from_tag()
#     cover_page_num = custom_cover_label if custom_cover_label is not None else "Cover"
#     _append_rows(cover_page_num, cover_imgs, "Cover")
#     driver.switch_to.default_content()
#     logging.info(f"Cover: wrote {len(cover_imgs)} images for page number {cover_page_num}. Page number assigned: {cover_page_num} (Cover)")

#     # After cover, increment if fallback is used (if label present, use for next as increment base)
#     if custom_cover_label:
#         try:
#             page_number = int(custom_cover_label)
#         except Exception:
#             pass
#     else:
#         page_number = 1
#     page_number += 1

#     try:
#         next_btn = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[@data-block='nextPage' or @aria-label='Next' or .//span[normalize-space()='Next']]")))
#         next_btn.click()
#         logging.info("Clicked Next to first spread; waiting for refresh.")
#         _wait_dom_refresh([cover_iframe])
#     except TimeoutException:
#         logging.info("No spreads after cover; saving Excel now.")

#     while True:
#         try:
#             left_iframe, new_pageno_left = _process_iframe(LEFT_IFRAME_XPATH, "Left Page", page_number)
#             logging.info(f"Page number assigned: {new_pageno_left} (Left Page)")
#             # If the custom label is integer-like, update page_number for right
#             try:
#                 page_number = int(new_pageno_left)
#             except Exception:
#                 pass
#             page_number += 1

#             right_iframe, new_pageno_right = _process_iframe(RIGHT_IFRAME_XPATH, "Right Page", page_number)
#             logging.info(f"Page number assigned: {new_pageno_right} (Right Page)")
#             try:
#                 page_number = int(new_pageno_right)
#             except Exception:
#                 pass
#             page_number += 1

#             next_btn = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[@data-block='nextPage' or @aria-label='Next' or .//span[normalize-space()='Next']]")))
#             next_btn.click()
#             logging.info("Clicked Next; waiting for next spread.")
#             _wait_dom_refresh([left_iframe, right_iframe])

#         except TimeoutException:
#             logging.info("Reached end of ebook or next spread unavailable; finishing.")
#             break
#         except Exception as e:
#             logging.error(f"Unexpected error during spread processing: {e}", exc_info=True)
#             break

#     logging.info(f"Saving Excel workbook to '{xlsx_file}'.")
#     wb.save(xlsx_file)
#     logging.info("Excel saved successfully.")
#     driver.close()
#     logging.info("Closed the current tab.")
#     if driver.window_handles:
#         driver.switch_to.window(driver.window_handles[0])
#         logging.info("Switched back to main/original window.")
import logging
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from openpyxl import Workbook
from pathlib import Path

def scrape_ebook_full_flow_with_xlsx(driver, xlsx_file="ebook_images.xlsx", wait_time=300, settle_sec=0.8):

    wait = WebDriverWait(driver, wait_time)
    COVER_IFRAME_XPATH = "//iframe[contains(@title,'Main Page')]"
    LEFT_IFRAME_XPATH = "//iframe[contains(@title,'Left Page')]"
    RIGHT_IFRAME_XPATH = "//iframe[contains(@title,'Right Page')]"

    wb = Workbook()
    ws = wb.active
    ws.title = "Images"
    ws.append(["S.No.", "Page Number", "Image SRC", "Alt Text"])
    serial_no = 1
    page_number = 1  # incremented if page label not found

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

    def _append_rows(curr_page_num, images, side_tag):
        nonlocal serial_no
        for img in images:
            alt = img.get_attribute("alt")  # or "[No alt text]"
            if alt:  # only proceed if alt text is not empty or None
                src = img.get_attribute("src")
                ws.append([serial_no, curr_page_num, src, alt])
                serial_no += 1

    def _get_pagenum_from_tag():
        patterns = [
            #"p.s1.f2.fs6",  # grade 5
            "p.s1.f2.fs11",  # grade 5 and 6 (both)
            "p.s1.x2.fs6.f0",
            "p.s1.f1.fs9 > span"
        ]  # Expand as needed 

        def _search_p_tags(container):
            for pattern in patterns:
                try:
                    p_tags = container.find_elements(By.CSS_SELECTOR, pattern)
                    for p_tag in p_tags:
                        label = None
                        # 1. Try <span aria-hidden="true">
                        try:
                            span = p_tag.find_element(By.CSS_SELECTOR, "span[aria-hidden='true']")
                            label = span.text.strip()
                            if label:
                                logging.info(f"Page label from span[aria-hidden]: '{label}' ({pattern})")
                                return label
                        except Exception:
                            pass
                        # 2. Try any <span> (fallback)
                        try:
                            span = p_tag.find_element(By.CSS_SELECTOR, "span")
                            label = span.text.strip()
                            if label:
                                logging.info(f"Page label from generic <span>: '{label}' ({pattern})")
                                return label
                        except Exception:
                            pass
                        # 3. Fallback: the <p> text itself
                        label = p_tag.text.strip()
                        if label:
                            logging.info(f"Page label from <p>: '{label}' ({pattern})")
                            return label
                except Exception:
                    continue
            return None

        # Step 1: Try to find inside footer first
        try:
            footer = driver.find_element(By.TAG_NAME, "footer")
            label = _search_p_tags(footer)
            if label:
                return label
        except Exception:
            logging.info("No <footer> tag found or no label found inside footer.")

        # Step 2: If not found in footer, try whole document
        try:
            body = driver.find_element(By.TAG_NAME, "body")
            label = _search_p_tags(body)
            if label:
                logging.info("Page label found outside footer.")
                return label
        except Exception:
            logging.info("No page label found outside footer either.")

        logging.info("No page number found using patterns.")
        return None

    def _process_iframe(iframe_xpath, side_tag, fallback_page_num):
        try:
            iframe = wait.until(EC.presence_of_element_located((By.XPATH, iframe_xpath)))
        except TimeoutException:
            logging.info(f"{side_tag}: iframe not found; skipping.")
            return None, fallback_page_num

        logging.info(f"{side_tag}: switching into iframe.")
        driver.switch_to.frame(iframe)

        custom_page_num = _get_pagenum_from_tag()
        used_pageno = custom_page_num if custom_page_num is not None else fallback_page_num

        images = driver.find_elements(By.TAG_NAME, "img")
        _append_rows(used_pageno, images, side_tag)
        driver.switch_to.default_content()
        logging.info(f"{side_tag}: wrote {len(images)} images for page number {used_pageno}.")
        return iframe, used_pageno

    # Switch window, initial load, cover page logic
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

    try:
        cover_iframe = wait.until(EC.presence_of_element_located((By.XPATH, COVER_IFRAME_XPATH)))
    except TimeoutException:
        cover_iframe = wait.until(EC.presence_of_element_located((By.TAG_NAME, "iframe")))

    driver.switch_to.frame(cover_iframe)
    cover_imgs = driver.find_elements(By.TAG_NAME, "img")
    custom_cover_label = _get_pagenum_from_tag()
    cover_page_num = custom_cover_label if custom_cover_label is not None else "Cover"
    _append_rows(cover_page_num, cover_imgs, "Cover")
    driver.switch_to.default_content()
    logging.info(f"Cover: wrote {len(cover_imgs)} images for page number {cover_page_num}.")

    if custom_cover_label:
        try:
            page_number = int(custom_cover_label)
        except Exception:
            pass
    else:
        page_number = 1
    page_number += 1

    try:
        next_btn = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[@data-block='nextPage' or @aria-label='Next' or .//span[normalize-space()='Next']]")))
        next_btn.click()
        logging.info("Clicked Next to first spread; waiting for refresh.")
        _wait_dom_refresh([cover_iframe])
    except TimeoutException:
        logging.info("No spreads after cover; saving Excel now.")

    while True:
        try:
            left_iframe, new_pageno_left = _process_iframe(LEFT_IFRAME_XPATH, "Left Page", page_number)
            logging.info(f"Page number assigned: {new_pageno_left} (Left Page)")
            try:
                page_number = int(new_pageno_left)
            except Exception:
                pass
            page_number += 1

            right_iframe, new_pageno_right = _process_iframe(RIGHT_IFRAME_XPATH, "Right Page", page_number)
            logging.info(f"Page number assigned: {new_pageno_right} (Right Page)")
            try:
                page_number = int(new_pageno_right)
            except Exception:
                pass
            page_number += 1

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
    # Get directory where this script lives
    base_dir = Path(__file__).parent

    # Build full path to save Excel in same folder
    excel_path = base_dir / xlsx_file

    wb.save(excel_path)
    logging.info("Excel saved successfully.")
    driver.close()
    logging.info("Closed the current tab.")
    if driver.window_handles:
        driver.switch_to.window(driver.window_handles[0])
        logging.info("Switched back to main/original window.")
