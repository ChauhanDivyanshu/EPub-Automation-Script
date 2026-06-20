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

# import pandas as pd
# import logging
# import re
# from pathlib import Path


# def natural_sort_key(s):
#     """Custom sort key to handle mixed numeric-alpha page numbers, e.g., 4, 4A, 4B."""
#     parts = re.split(r'(\d+)', str(s))
#     return [int(text) if text.isdigit() else text.lower() for text in parts]


# def compare_alttext_pageno_with_cross_check(output_path, input_path, generated_path):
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
#         'imagesrc': 'src',
#         'src': 'src'
#     })

#     # Check required columns
#     required_gen_cols = ['pageno', 'alttext', 'src']
#     required_input_cols = ['pageno', 'alttext']
#     for c in required_gen_cols:
#         if c not in df_generated.columns:
#             raise KeyError(f"Missing column '{c}' in generated file")
#     for c in required_input_cols:
#         if c not in df_input.columns:
#             raise KeyError(f"Missing column '{c}' in input file")

#     results = []

#     all_pages = sorted(set(df_input['pageno']).union(set(df_generated['pageno'])), key=natural_sort_key)

#     for page in all_pages:
#         input_alts = df_input[df_input['pageno'] == page]['alttext'].tolist()
#         generated_alts = df_generated[df_generated['pageno'] == page][['alttext', 'src']]

#         generated_alt_set = set(generated_alts['alttext'].tolist())
#         input_alt_set = set(input_alts)

#         # For each alt text in input, check if it exists in generated alt text for the page
#         for alt in input_alts:
#             if alt in generated_alt_set:
#                 src_val = generated_alts[generated_alts['alttext'] == alt]['src'].values[0]
#                 status = "Yes"
#             else:
#                 src_val = ''
#                 status = "Missing in Generated"
#             results.append({'pageno': page, 'alttext': alt, 'src': src_val, 'Match Status': status})

#         # For each alt text in generated, check if it exists in input alt text for the page
#         for _, row in generated_alts.iterrows():
#             alt = row['alttext']
#             src_val = row['src']
#             if alt not in input_alt_set:
#                 results.append({'pageno': page, 'alttext': alt, 'src': src_val, 'Match Status': "Missing in Input"})

#     output_df = pd.DataFrame(results)

#     # Natural sort by page number
#     output_df['pageno_sort'] = output_df['pageno'].astype(str)
#     output_df = output_df.sort_values('pageno_sort', key=lambda x: x.map(natural_sort_key))

#     # Rename columns
#     output_df = output_df.rename(columns={'pageno': 'Page No', 'alttext': 'Alt Text', 'src': 'Generate Src'})

#     output_df.to_excel(output_path, index=False)

#     # Log summary counts
#     counts = output_df['Match Status'].value_counts()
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

#     compare_alttext_pageno_with_cross_check(output_file, input_file, generated_file)
#     print(f"Comparison done. Output saved to {output_file}")

# import pandas as pd
# import logging
# import re
# from pathlib import Path

# def natural_sort_key(s):
#     """Sort key for mixed numeric/alpha values (e.g. '4', '4A')."""
#     parts = re.split(r'(\d+)', str(s))
#     return [int(text) if text.isdigit() else text.lower() for text in parts]

# def clean_text(text):
#     if isinstance(text, str):
#         # Replace non-breaking spaces with regular spaces, strip, lowercase,
#         # and collapse multiple spaces into one
#         return ' '.join(text.replace('\xa0', ' ').strip().lower().split())
#     return text

# def clean_page_no(text):
#     if isinstance(text, str):
#         # Normalize page number similarly
#         return ' '.join(text.replace('\xa0', ' ').strip().lower().split())
#     return str(text)

# def compare_alttext_pageno_cross_strict(output_path, input_path, generated_path):
#     logging.info(f"Starting comparison: input='{input_path}', generated='{generated_path}'")

#     df_input = pd.read_excel(input_path)
#     df_generated = pd.read_excel(generated_path)

#     logging.info(f"Input columns: {df_input.columns.tolist()}")
#     logging.info(f"Generated columns: {df_generated.columns.tolist()}")

#     # Normalize column names
#     df_input.columns = df_input.columns.str.strip().str.lower().str.replace(' ', '').str.replace('.', '')
#     df_generated.columns = df_generated.columns.str.strip().str.lower().str.replace(' ', '').str.replace('.', '')

#     # Standardize key columns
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
#         'imagesrc': 'src',
#         'src': 'src'
#     })

#     # Check for required columns
#     for col in ['pageno', 'alttext']:
#         if col not in df_input.columns:
#             raise KeyError(f"Missing column '{col}' in input file")
#     for col in ['pageno', 'alttext']:
#         if col not in df_generated.columns:
#             raise KeyError(f"Missing column '{col}' in generated file")

#     # Normalize page numbers to ensure consistent matching
#     df_input['pageno'] = df_input['pageno'].apply(clean_page_no)
#     df_generated['pageno'] = df_generated['pageno'].apply(clean_page_no)

#     results = []

#     all_pages = sorted(set(df_input['pageno']).union(set(df_generated['pageno'])), key=natural_sort_key)

#     for page in all_pages:
#         # Clean alt texts for comparison
#         input_alts = df_input[df_input['pageno'] == page]['alttext'].apply(clean_text).tolist()
#         gen_alts = df_generated[df_generated['pageno'] == page]['alttext'].apply(clean_text).tolist()

#         for alt in input_alts:
#             if alt in gen_alts:
#                 status = "Yes"
#             else:
#                 status = "Missing in Generated"
#             results.append({'Page No': page, 'Alt Text': alt, 'Match Status': status})

#         for alt in gen_alts:
#             if alt not in input_alts:
#                 results.append({'Page No': page, 'Alt Text': alt, 'Match Status': "Missing in Input"})

#     output_df = pd.DataFrame(results)

#     # Sort output by page number for readability
#     output_df = output_df.sort_values('Page No', key=lambda x: x.map(natural_sort_key))

#     # Keep only the required columns
#     output_df = output_df[['Page No', 'Alt Text', 'Match Status']]
#     output_df.to_excel(output_path, index=False)

#     counts = output_df['Match Status'].value_counts()
#     for status, count in counts.items():
#         logging.info(f"{count} rows marked as '{status}'")

#     logging.info(f"Comparison completed and saved to '{output_path}'")

# if __name__ == "__main__":
#     logging.basicConfig(level=logging.INFO, format='[%(asctime)s] %(levelname)s - %(message)s')
#     base_dir = Path(__file__).parent
#     input_file = base_dir / 'Book1.xlsx'
#     generated_file = base_dir / 'ebook_images.xlsx'
#     output_file = base_dir / 'comparison_result.xlsx'

#     compare_alttext_pageno_cross_strict(output_file, input_file, generated_file)
#     print(f"Comparison done. Output saved to {output_file}")


import pandas as pd
import logging
import re
from pathlib import Path

def roman_to_int(roman):
    """Convert Roman numeral string to integer."""
    if not isinstance(roman, str):
        return None
    roman = roman.lower()
    roman_map = {'i': 1, 'v': 5, 'x': 10, 'l': 50, 'c': 100, 'd': 500, 'm': 1000}
    result = 0
    prev_value = 0
    for char in reversed(roman):
        if char not in roman_map:
            return None
        value = roman_map[char]
        if value < prev_value:
            result -= value
        else:
            result += value
        prev_value = value
    return result

def natural_sort_key(s):
    """Sort key that understands numeric values and Roman numerals, and supports 'cover'."""
    s_clean = str(s).strip().lower()
    if s_clean == "cover":
        # Assign a value so 'cover' comes first 
        return (0,)  
    # Check if roman numeral
    roman_val = roman_to_int(s_clean)
    if roman_val is not None:
        # return tuple with roman converted, to sort by number
        return (1, roman_val)
    # Otherwise, fallback to mixed numeric alpha sorting
    parts = re.split(r'(\d+)', s_clean)
    return (2,) + tuple(int(text) if text.isdigit() else text for text in parts)

def clean_text(text):
    if isinstance(text, str):
        # Replace non-breaking spaces with regular spaces, strip, lowercase,
        # and collapse multiple spaces into one
        return ' '.join(text.replace('\xa0', ' ').strip().lower().split())
    return text

def clean_page_no(text):
    if isinstance(text, str):
        # Normalize page number similarly
        return ' '.join(text.replace('\xa0', ' ').strip().lower().split())
    return str(text)

def compare_alttext_pageno_cross_strict(output_path, input_path, generated_path):
    logging.info(f"Starting comparison: input='{input_path}', generated='{generated_path}'")

    df_input = pd.read_excel(input_path)
    df_generated = pd.read_excel(generated_path)

    logging.info(f"Input columns: {df_input.columns.tolist()}")
    logging.info(f"Generated columns: {df_generated.columns.tolist()}")

    # Normalize column names
    df_input.columns = df_input.columns.str.strip().str.lower().str.replace(' ', '').str.replace('.', '')
    df_generated.columns = df_generated.columns.str.strip().str.lower().str.replace(' ', '').str.replace('.', '')

    # Standardize key columns
    df_input = df_input.rename(columns={
        'inputpageno': 'pageno',
        'pageno': 'pageno',
        'pagenumber': 'pageno',
        'alttext': 'alttext'
    })
    df_generated = df_generated.rename(columns={
        'pageno': 'pageno',
        'pagenumber': 'pageno',
        'alttext': 'alttext',
        'imagesrc': 'src',
        'src': 'src'
    })

    # Check for required columns
    for col in ['pageno', 'alttext']:
        if col not in df_input.columns:
            raise KeyError(f"Missing column '{col}' in input file")
    for col in ['pageno', 'alttext']:
        if col not in df_generated.columns:
            raise KeyError(f"Missing column '{col}' in generated file")

    # Normalize page numbers
    df_input['pageno'] = df_input['pageno'].apply(clean_page_no)
    df_generated['pageno'] = df_generated['pageno'].apply(clean_page_no)

    results = []

    all_pages = sorted(set(df_input['pageno']).union(set(df_generated['pageno'])), key=natural_sort_key)

    for page in all_pages:
        input_alts = df_input[df_input['pageno'] == page]['alttext'].apply(clean_text).tolist()
        gen_alts = df_generated[df_generated['pageno'] == page]['alttext'].apply(clean_text).tolist()

        for alt in input_alts:
            if alt in gen_alts:
                status = "Yes"
            else:
                status = "Missing in Generated"
            results.append({'Page No': page, 'Alt Text': alt, 'Match Status': status})

        for alt in gen_alts:
            if alt not in input_alts:
                results.append({'Page No': page, 'Alt Text': alt, 'Match Status': "Missing in Input"})

    output_df = pd.DataFrame(results)

    # Sort output by page number with custom key for cover and roman numerals
    output_df = output_df.sort_values('Page No', key=lambda x: x.map(natural_sort_key))

    # Keep only the required columns
    output_df = output_df[['Page No', 'Alt Text', 'Match Status']]
    output_df.to_excel(output_path, index=False)

    counts = output_df['Match Status'].value_counts()
    for status, count in counts.items():
        logging.info(f"{count} rows marked as '{status}'")

    logging.info(f"Comparison completed and saved to '{output_path}'")

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format='[%(asctime)s] %(levelname)s - %(message)s')
    base_dir = Path(__file__).parent
    input_file = base_dir / 'Book1.xlsx'
    generated_file = base_dir / 'ebook_images.xlsx'
    output_file = base_dir / 'comparison_result.xlsx'

    compare_alttext_pageno_cross_strict(output_file, input_file, generated_file)
    print(f"Comparison done. Output saved to {output_file}")
