# import pandas as pd
# import os

# # Define the directory containing the Nessus CSV files
# directory = r'C:\Users\Devendra\Desktop\NessusScan'  # Change this to your directory path

# # Initialize an empty DataFrame to hold the combined data
# combined_df = pd.DataFrame()

# # Loop through each file in the directory
# for filename in os.listdir(directory):
#     if filename.endswith(".csv"):  # Check if the file is a CSV
#         file_path = os.path.join(directory, filename)
#         # Read each CSV file into a DataFrame
#         df = pd.read_csv(file_path)
#         # Append the data to the combined DataFrame
#         combined_df = pd.concat([combined_df, df], ignore_index=True)

# # Select relevant columns
# relevant_columns = ['Host', 'Risk', 'Name', 'Description']
# combined_df = combined_df[relevant_columns]

# # Ensure there are no duplicate rows
# combined_df.drop_duplicates(inplace=True)

# # Convert Risk column to string
# combined_df['Risk'] = combined_df['Risk'].astype(str)

# # Debugging: Print unique values in the 'Risk' column
# print("Unique values in 'Risk' column before cleaning:")
# print(combined_df['Risk'].unique())

# # Save the grouped data to an Excel file with each risk category in separate sheets
# with pd.ExcelWriter(r'C:\Users\Devendra\Desktop\NessusScan\consolidated_nessus_by_Risk.xlsx') as writer:
#     for risk_level in combined_df['Risk'].unique():
#         # Ensure the sheet name is valid
#         sheet_name = risk_level.replace('/', '_').replace('\\', '_')
#         risk_df = combined_df[combined_df['Risk'] == risk_level]
#         risk_df.to_excel(writer, sheet_name=sheet_name, index=False)

# print(f"Consolidated Excel file created with data categorized by risk levels.")
######################################################################################################
import pandas as pd
import os

# Define the directory containing the Nessus CSV files
directory = r'C:\Users\Devendra\Desktop\CyberForte\Testings\Infocouncil\Firewall'  # Change this to your directory path

# Initialize an empty DataFrame to hold the combined data
combined_df = pd.DataFrame()

# Loop through each file in the directory
for filename in os.listdir(directory):
    if filename.endswith(".csv"):  # Check if the file is a CSV
        file_path = os.path.join(directory, filename)
        # Read each CSV file into a DataFrame, with encoding handling
        try:
            df = pd.read_csv(file_path, encoding='utf-8')
        except UnicodeDecodeError:
            df = pd.read_csv(file_path, encoding='ISO-8859-1')
        # Append the data to the combined DataFrame
        combined_df = pd.concat([combined_df, df], ignore_index=True)

# Select relevant columns
relevant_columns = ['Host', 'Risk', 'Name', 'Description']
combined_df = combined_df[relevant_columns]

# Ensure there are no duplicate rows
combined_df.drop_duplicates(inplace=True)

# Convert Risk column to string
combined_df['Risk'] = combined_df['Risk'].astype(str)

# Debugging: Print unique values in the 'Risk' column
print("Unique values in 'Risk' column before cleaning:")
print(combined_df['Risk'].unique())

# Save the grouped data to an Excel file with each risk category in separate sheets
output_path = r'C:\Users\Devendra\Desktop\CyberForte\Testings\Infocouncil\Firewall\consolidated_nessus_by_Risk.xlsx'

# Ensure unique and valid sheet names, trim length and remove invalid characters
def sanitize_sheet_name(name):
    name = name.replace('/', '_').replace('\\', '_').replace('*', '_').replace('?', '_')  # Replace invalid characters
    return name[:31]  # Excel sheet names must be <=31 characters

# Save the data categorized by risk levels into separate sheets
with pd.ExcelWriter(output_path) as writer:
    for risk_level in combined_df['Risk'].unique():
        # Ensure the sheet name is valid
        sheet_name = sanitize_sheet_name(risk_level)
        risk_df = combined_df[combined_df['Risk'] == risk_level]
        risk_df.to_excel(writer, sheet_name=sheet_name, index=False)

print(f"Consolidated Excel file created with data categorized by risk levels at {output_path}.")
