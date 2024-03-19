import pandas as pd
import os

# Load the CSV file without headers
csv_file_path = r"C:\Users\mohammed.fawwaaz\OneDrive - City of Cincinnati\Documents\GitHub\WOkring\lidar_dataa.csv"
df = pd.read_csv(csv_file_path, header=None)

# Add column headers
column_headers = ['Regular Timestamp', 'Timestamp Number', 'confidence', 'angle', 'distance', 'x', 'y']
df.columns = column_headers

# Save the DataFrame with headers back to a new CSV file
output_file_path = r"C:\Users\mohammed.fawwaaz\OneDrive - City of Cincinnati\Documents\GitHub\WOkring\Output\Data.csv"  # Use forward slashes or raw string literals for file paths
df.to_csv(output_file_path, index=False)

print(f"CSV file with headers saved to: {output_file_path}")

# Load the CSV file
csv_file_path = r"C:\Users\mohammed.fawwaaz\OneDrive - City of Cincinnati\Documents\GitHub\WOkring\Output\Data.csv"  # Use forward slashes or raw string literals for file paths
df = pd.read_csv(csv_file_path)

# Filter rows where 'confidence' is less than 10 and 0 is not found in 'distance', 'x', or 'y'
df_filtered = df[(df['confidence'] >= 10) & (df[['distance', 'x', 'y']] != 0).all(axis=1)]

# Save the filtered DataFrame to a new CSV file
output_file_path = r"C:\Users\mohammed.fawwaaz\OneDrive - City of Cincinnati\Documents\GitHub\WOkring\Output\confident_data.csv"  # Use forward slashes or raw string literals for file paths
df_filtered.to_csv(output_file_path, index=False)

print(f"Filtered CSV file saved to: {output_file_path}")

# Load the original CSV file
original_csv_path = r"C:\Users\mohammed.fawwaaz\OneDrive - City of Cincinnati\Documents\GitHub\WOkring\Output\confident_data.csv"  # Use forward slashes or raw string literals for file paths
df_original = pd.read_csv(original_csv_path)

# Specify the columns you want to keep in the new CSV file
columns_to_keep = ['angle', 'distance', 'x', 'y']

# Create a new DataFrame with only the specified columns
df_filtered = df_original[columns_to_keep]

# Display the new DataFrame
print("New DataFrame with selected columns:")
print(df_filtered)

# Save the new DataFrame to a new CSV file
output_csv_path = r"C:\Users\mohammed.fawwaaz\OneDrive - City of Cincinnati\Documents\GitHub\WOkring\Output\Data_Final.csv"  # Use forward slashes or raw string literals for file paths
df_filtered.to_csv(output_csv_path, index=False)

print(f"\nFiltered CSV file saved to: {output_csv_path}")

# Removing unwanted files
os.remove(r"C:\Users\mohammed.fawwaaz\OneDrive - City of Cincinnati\Documents\GitHub\WOkring\Output\Data.csv")
os.remove(r"C:\Users\mohammed.fawwaaz\OneDrive - City of Cincinnati\Documents\GitHub\WOkring\Output\confident_data.csv")
