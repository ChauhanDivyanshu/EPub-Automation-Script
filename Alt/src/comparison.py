# import pandas as pd
# import logging
# from pathlib import Path

# def compare_alttext_pageno_with_logging(output_path, input_path, generated_path):
#     logging.info(f"Starting comparison: input='{input_path}', generated='{generated_path}'")

#     df_input = pd.read_excel(input_path)
#     df_generated = pd.read_excel(generated_path)

#     logging.info(f"Input columns: {df_input.columns.tolist()}")
#     logging.info(f"Generated columns: {df_generated.columns.tolist()}")

#     # Normalize columns: trim, lowercase, remove spaces and dots
#     df_input.columns = df_input.columns.str.strip().str.lower().str.replace(' ', '').str.replace('.', '')
#     df_generated.columns = df_generated.columns.str.strip().str.lower().str.replace(' ', '').str.replace('.', '')

#     # Rename to standard names
#     df_input = df_input.rename(columns={
#         'inputpageno': 'pageno',
#         'pageno': 'pageno',
#         'pagenumber': 'pageno',
#         'alttext': 'alttext',
#     })
#     df_generated = df_generated.rename(columns={
#         'pageno': 'pageno',
#         'pagenumber': 'pageno',
#         'alttext': 'alttext',
#         'alttextinput': 'alttext'
#     })

#     # Check for presence of required columns
#     for col in ['alttext', 'pageno']:
#         if col not in df_input.columns:
#             logging.error(f"Column '{col}' missing in input file.")
#             return
#         if col not in df_generated.columns:
#             logging.error(f"Column '{col}' missing in generated file.")
#             return

#     # Merge on pageno and alttext outer join to capture all rows
#     merged = pd.merge(
#         df_input,
#         df_generated,
#         on=['pageno', 'alttext'],
#         how='outer',
#         suffixes=('_input', '_generated'),
#         indicator=True
#     )

#     def determine_match(row):
#         if row['_merge'] == 'both':
#             return 'Yes'
#         elif row['_merge'] == 'left_only':
#             return 'Missing in Generated'
#         elif row['_merge'] == 'right_only':
#             return 'Missing in Input'
#         else:
#             return 'No'

#     merged['Match Status'] = merged.apply(determine_match, axis=1)

#     # Select columns for output including both alttext versions and page number
#     output_cols = ['pageno', 'alttext_input', 'alttext_generated', 'Match Status']

#     # Save to output file
#     merged.to_excel(output_path, index=False, columns=output_cols)

#     counts = merged['Match Status'].value_counts()
#     for status, count in counts.items():
#         logging.info(f"Rows with status '{status}': {count}")

#     logging.info(f"Comparison saved to '{output_path}'")

# if __name__ == "__main__":
#     logging.basicConfig(
#         level=logging.INFO,
#         format="[%(asctime)s] %(levelname)s - %(message)s"
#     )
#     base_dir = Path(__file__).resolve().parent
#     input_file = base_dir / 'Book1.xlsx'
#     generated_file = base_dir / 'ebook_images.xlsx'
#     output_file = base_dir / 'comparison_result.xlsx'

#     compare_alttext_pageno_with_logging(output_file, input_file, generated_file)
#     print(f"Comparison completed. Output saved to '{output_file}'")


# import pandas as pd
# import logging
# from pathlib import Path

# def compare_alttext_pageno_with_logging(output_path, input_path, generated_path):
#     logging.info(f"Starting comparison: input='{input_path}', generated='{generated_path}'")

#     df_input = pd.read_excel(input_path)
#     df_generated = pd.read_excel(generated_path)

#     logging.info(f"Input columns: {df_input.columns.tolist()}")
#     logging.info(f"Generated columns: {df_generated.columns.tolist()}")

#     # Normalize columns: strip spaces, lowercase, remove dots
#     df_input.columns = df_input.columns.str.strip().str.lower().str.replace(' ', '').str.replace('.', '')
#     df_generated.columns = df_generated.columns.str.strip().str.lower().str.replace(' ', '').str.replace('.', '')

#     # Rename to standard names
#     df_input = df_input.rename(columns={
#         'inputpageno': 'pageno',
#         'pageno': 'pageno',
#         'pagenumber': 'pageno',
#         'alttext': 'alttext',
#     })

#     df_generated = df_generated.rename(columns={
#         'pageno': 'pageno',
#         'pagenumber': 'pageno',
#         'alttext': 'alttext',
#         'imagesrc': 'src',  # adjust to actual column name in generated file
#         'src': 'src'
#     })

#     # Verify required columns exist
#     for col in ['alttext', 'pageno']:
#         if col not in df_input.columns:
#             logging.error(f"Column '{col}' missing in input file.")
#             raise KeyError(f"Input file missing required column: {col}")
#         if col not in df_generated.columns:
#             logging.error(f"Column '{col}' missing in generated file.")
#             raise KeyError(f"Generated file missing required column: {col}")

#     if 'src' not in df_generated.columns:
#         logging.error(f"'src' column missing in generated file.")
#         raise KeyError("Generated file missing required column: src")

#     # Merge on pageno and alttext
#     merged = pd.merge(
#         df_input,
#         df_generated,
#         on=['pageno', 'alttext'],
#         how='outer',
#         suffixes=('_input', '_generated'),
#         indicator=True
#     )

#     def determine_match(row):
#         if row['_merge'] == 'both':
#             return 'Yes'
#         elif row['_merge'] == 'left_only':
#             return 'Missing in Generated'
#         elif row['_merge'] == 'right_only':
#             return 'Missing in Input'
#         else:
#             return 'No'

#     merged['Match Status'] = merged.apply(determine_match, axis=1)

#     # Prepare output dataframe with requested column names
#     output_df = merged[['pageno', 'alttext', 'src', 'Match Status']].copy()
#     output_df.columns = ['Page No.', 'Alt Text', 'Generate Src', 'Match Status']

#     output_df.to_excel(output_path, index=False)

#     counts = output_df['Match Status'].value_counts()
#     for status, count in counts.items():
#         logging.info(f"Rows with status '{status}': {count}")

#     logging.info(f"Comparison saved to '{output_path}'")

# if __name__ == "__main__":
#     logging.basicConfig(
#         level=logging.INFO,
#         format="[%(asctime)s] %(levelname)s - %(message)s"
#     )

#     base_dir = Path(__file__).resolve().parent
#     input_file = base_dir / 'Book1.xlsx'
#     generated_file = base_dir / 'ebook_images.xlsx'
#     output_file = base_dir / 'comparison_result.xlsx'

#     compare_alttext_pageno_with_logging(output_file, input_file, generated_file)
#     print(f"Comparison completed. Output saved to '{output_file}'")


# import pandas as pd
# import logging
# import re
# from pathlib import Path

# def natural_sort_key(s):
#     """Custom sort key to handle mixed numeric-alpha page numbers, e.g., 4, 4A, 4B."""
#     parts = re.split('(\d+)', str(s))
#     return [int(text) if text.isdigit() else text.lower() for text in parts]

# def compare_alttext_pageno_with_logging(output_path, input_path, generated_path):
#     logging.info(f"Starting comparison: input='{input_path}', generated='{generated_path}'")

#     df_input = pd.read_excel(input_path)
#     df_generated = pd.read_excel(generated_path)

#     logging.info(f"Input columns: {df_input.columns.tolist()}")
#     logging.info(f"Generated columns: {df_generated.columns.tolist()}")

#     # Normalize columns: trim spaces, lowercase, remove dots/spaces for consistent matching
#     df_input.columns = df_input.columns.str.strip().str.lower().str.replace(' ', '').str.replace('.', '')
#     df_generated.columns = df_generated.columns.str.strip().str.lower().str.replace(' ', '').str.replace('.', '')

#     # Rename important columns to standard keys
#     df_input = df_input.rename(columns={
#         'inputpageno': 'pageno',
#         'pageno': 'pageno',
#         'pagenumber': 'pageno',
#         'alttext': 'alttext'
#     })
#     df_generated = df_generated.rename(columns={
#         'pageno': 'pageno',
#         'pagenumber': 'pageno',
#         'alttext': 'alttext',
#         'imagesrc': 'src',  # adjust if needed
#         'src': 'src'
#     })

#     # Check for required columns
#     for col in ['pageno', 'alttext', 'src']:
#         if col not in df_generated.columns:
#             raise KeyError(f"Missing column '{col}' in generated file")
#     for col in ['pageno', 'alttext']:
#         if col not in df_input.columns:
#             raise KeyError(f"Missing column '{col}' in input file")

#     # Merge with outer join on page number and alt text
#     merged = pd.merge(df_input, df_generated, on=['pageno', 'alttext'], how='outer',
#                       suffixes=('_input', '_generated'), indicator=True)

#     # Determine match status
#     def determine_match(row):
#         if row['_merge'] == 'both':
#             return 'Yes'
#         elif row['_merge'] == 'left_only':
#             return 'Missing in Generated'
#         elif row['_merge'] == 'right_only':
#             return 'Missing in Input'
#         else:
#             return 'No'

#     merged['Match Status'] = merged.apply(determine_match, axis=1)

#     # Sort by page number with natural sort to handle 4,4A,4B etc.
#     merged['pageno_sort'] = merged['pageno'].astype(str)
#     merged = merged.sort_values('pageno_sort', key=lambda x: x.map(natural_sort_key))

#     # Select desired columns and rename headers
#     output = merged[['pageno', 'alttext', 'src', 'Match Status']].copy()
#     output.columns = ['Page No', 'Alt Text', 'Generate Src', 'Match Status']

#     # Save to Excel
#     output.to_excel(output_path, index=False)

#     # Log summary counts
#     counts = output['Match Status'].value_counts()
#     for status, count in counts.items():
#         logging.info(f"{count} rows marked as '{status}'")

#     logging.info(f"Comparison completed and saved to '{output_path}'")

# if __name__ == "__main__":
#     logging.basicConfig(level=logging.INFO,
#                         format='[%(asctime)s] %(levelname)s - %(message)s')

#     base_dir = Path(__file__).parent
#     input_file = base_dir / 'Book1.xlsx'
#     generated_file = base_dir / 'ebook_images.xlsx'
#     output_file = base_dir / 'comparison_result.xlsx'

#     compare_alttext_pageno_with_logging(output_file, input_file, generated_file)
#     print(f"Comparison done. Output saved to {output_file}")
