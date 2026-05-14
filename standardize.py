import pandas as pd
import os

input_root = 'raw_data'
output_root = 'standardized_data'

# Ensure the output base folder exists
if not os.path.exists(output_root):
    os.makedirs(output_root)

def clean_and_format(file_path):
    # 1. Read the file, converting common "error" strings like #### to actual empty values
    df = pd.read_excel(file_path, na_values=['####', '####', 'NAN', 'N/A'])
    
    # 2. Standardize column headers
    df.columns = [str(col).strip().replace(' ', '_').title() for col in df.columns]
    
    # 3. Handle Dates
    # This looks for any column with "Date" in the name and converts it
    for col in df.columns:
        if 'Date' in col:
            # errors='coerce' turns unreadable dates into NaT (Not a Time) instead of crashing
            df[col] = pd.to_datetime(df[col], errors='coerce')
            
            # Convert to Day/Month/Year string format
            # Note: Keeping them as datetime objects is better for analysis, 
            # but this will make the Excel output look exactly like DD/MM/YYYY
            df[col] = df[col].dt.strftime('%d/%m/%Y')
            
    # 4. Fill remaining #### or empty cells with a clean blank or a 0 
    # depending on your preference. Here we just keep them as empty strings for readability.
    df = df.fillna('')
    
    return df

# os.walk "digs" through all subfolders
for root, dirs, files in os.walk(input_root):
    for filename in files:
        if filename.endswith('.xlsx') and not filename.startswith('~$'):
            file_path = os.path.join(root, filename)
            rel_path = os.path.relpath(root, input_root)
            output_dir = os.path.join(output_root, rel_path)
            
            if not os.path.exists(output_dir):
                os.makedirs(output_dir)
            
            print(f"Processing: {os.path.join(rel_path, filename)}")
            
            try:
                clean_df = clean_and_format(file_path)
                save_path = os.path.join(output_dir, f"ready_{filename}")
                
                # Save with the date format forced
                clean_df.to_excel(save_path, index=False)
            except Exception as e:
                print(f"Error processing {filename}: {e}")

print("\nDone! Dates are standardized and #### errors have been cleared.")
