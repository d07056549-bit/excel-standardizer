import pandas as pd
import os

# Set up your folders
input_folder = 'raw_data'
output_folder = 'standardized_data'

# Create folders if they don't exist
for folder in [input_folder, output_folder]:
    if not os.path.exists(folder):
        os.makedirs(folder)

def clean_and_format(file_path):
    # Read the file
    df = pd.read_excel(file_path)
    
    # Standardize column headers: remove spaces and capitalize
    df.columns = [str(col).strip().replace(' ', '_').title() for col in df.columns]
    
    # You can add specific column logic here for your 1,200+ column master file
    # Example: df = df.rename(columns={'Old_Name': 'New_Name'})
    
    return df

# Loop through your raw files
for filename in os.listdir(input_folder):
    if filename.endswith('.xlsx'):
        print(f"Standardizing: {filename}")
        full_path = os.path.join(input_folder, filename)
        
        clean_df = clean_and_format(full_path)
        
        # Save to the new folder
        clean_df.to_excel(os.path.join(output_folder, f"ready_{filename}"), index=False)

print("All files standardized and ready for the master dataset!")
