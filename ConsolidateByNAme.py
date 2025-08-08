import pandas as pd
import os

# Define the directory containing the Nessus CSV files
directory = r'C:\Users\Dev\Desktop\Servers'  # Change this to your directory path

# Initialize an empty DataFrame to hold the combined data
combined_df = pd.DataFrame()

# Loop through each file in the directory
for filename in os.listdir(directory):
    if filename.endswith(".csv"):  # Check if the file is a CSV
        file_path = os.path.join(directory, filename)
        # Try reading each CSV file into a DataFrame with different encodings
        try:
            df = pd.read_csv(file_path, encoding='utf-8')
        except UnicodeDecodeError:
            df = pd.read_csv(file_path, encoding='ISO-8859-1')  # Fallback to ISO-8859-1

        # Append the data to the combined DataFrame
        combined_df = pd.concat([combined_df, df], ignore_index=True)

# Select relevant columns
relevant_columns = ['Host', 'Risk', 'Name', 'Description']
combined_df = combined_df[relevant_columns]

# Ensure there are no duplicate rows
combined_df.drop_duplicates(inplace=True)

# Convert Risk column to string
combined_df['Risk'] = combined_df['Risk'].astype(str)

# Group by 'Name' and aggregate IP addresses, risk levels, and descriptions
grouped_df = combined_df.groupby('Name').agg({
    'Host': lambda x: ', '.join(x.unique()),  # Concatenate unique IP addresses
    'Risk': lambda x: ', '.join(x.astype(str).unique()),  # Convert risk levels to string and concatenate unique values
    'Description': 'first'  # Take the first description (assuming it's the same for each group)
}).reset_index()

# Specify the output file path
output_file_path = r'C:\Users\Dev\Desktop\Servers\consolidated_nessus_by_Vulnerability.xlsx'  # Change this to your desired path

# Save the grouped data to an Excel file
grouped_df.to_excel(output_file_path, index=False)

print(f"Consolidated Excel file created: {output_file_path}")
