import os
from openpyxl import Workbook, load_workbook
import logging

def create_workbook():
    wb = Workbook()
    logging.info("New Excel workbook created.")
    return wb

def save_workbook(workbook, folder, filename):
    try:
        os.makedirs(folder, exist_ok=True)
        filepath = os.path.join(folder, filename)
        workbook.save(filepath)
        logging.info(f"Workbook saved to {filepath}")
    except Exception as e:
        logging.error(f"Failed to save the Excel workbook: {e}")
        raise

def write_header(sheet, headers):
    for col_num, header in enumerate(headers, 1):  # 1-based indexing for Excel columns
        sheet.cell(row=1, column=col_num, value=header)
    logging.info("Headers written to Excel sheet.")

def write_rows(sheet, data_rows):
    for row_num, row_data in enumerate(data_rows, 2):  # Start writing from second row
        for col_num, cell_value in enumerate(row_data, 1):
            sheet.cell(row=row_num, column=col_num, value=cell_value)
    logging.info(f"Wrote {len(data_rows)} data rows to Excel sheet.")
