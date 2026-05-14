import pandas as pd
import os

input_root = 'raw_data'
output_root = 'standardized_data'

# Ensure the output base folder exists
if not os.path.exists(output_root):
    os.makedirs(output_root)

def clean_and_format(file_path):
    # Standard reading logic
    df = pd.read_excel(file_path)
    # Clean headers: Strip whitespace and Title Case (e.g., "date " -> "Date")
    df.columns = [str(col).strip().replace(' ', '_').title() for col in df.columns]
    return df

# os.walk "digs" through all subfolders
for root, dirs, files in os.walk(input_root):
    for filename in files:
        if filename.endswith('.xlsx') and not filename.startswith('~$'):
            # 1. Construct the full path to the source file
            file_path = os.path.join(root, filename)
            
            # 2. Determine the relative path to keep subfolder structure
            rel_path = os.path.relpath(root, input_root)
            output_dir = os.path.join(output_root, rel_path)
            
            # 3. Create the corresponding subfolder in 'standardized_data'
            if not os.path.exists(output_dir):
                os.makedirs(output_dir)
            
            print(f"Processing: {os.path.join(rel_path, filename)}")
            
            try:
                clean_df = clean_and_format(file_path)
                
                # 4. Save to the matching subfolder
                save_path = os.path.join(output_dir, f"ready_{filename}")
                clean_df.to_excel(save_path, index=False)
            except Exception as e:
                print(f"Error processing {filename}: {e}")

print("\nSuccess! All subfolders have been mirrored in 'standardized_data'.")
