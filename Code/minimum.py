import pandas as pd
import numpy as np
import os

# Replace 'your_file_path.csv' with the actual path to your CSV file
csv_file_path = r'C:\Users\mohammed.fawwaaz\OneDrive - City of Cincinnati\Documents\GitHub\WOkring\Output\interpolated_points.csv'

# Read the CSV file into a DataFrame
df = pd.read_csv(csv_file_path)

# Group the data by angle and calculate the standard deviation for each group
angle_groups = df.groupby('Angle')
std_dev_dict = {}

for angle, group in angle_groups:
    std_dev = np.std(group['Distance'])
    std_dev_dict[angle] = std_dev

# Create a mask to filter rows where distance is greater than 2 standard deviations
mask = df.apply(lambda row: std_dev_dict.get(row['Angle'], 0) > 1 * row['Distance'], axis=1)

# Apply the mask to filter rows
filtered_df = df[~mask]

# Save the filtered data to a new CSV file
output_csv_path = r'C:\Users\mohammed.fawwaaz\OneDrive - City of Cincinnati\Documents\GitHub\WOkring\Output\interpolatedData.csv'
filtered_df.to_csv(output_csv_path, index=False)

print(f"Filtered data saved to {output_csv_path}")


# Replace 'your_file_path.csv' with the actual path to your CSV file
csv_file_path = r'C:\Users\mohammed.fawwaaz\OneDrive - City of Cincinnati\Documents\GitHub\WOkring\Output\sorted_interpolated_points.csv'

# Read the CSV file into a DataFrame
interpolated_data = pd.read_csv(csv_file_path)

# Sort the DataFrame by 'Angle'
interpolated_data.sort_values(by='Angle', inplace=True)

# Extract the first corresponding data row for each unique angle
first_row_per_angle = interpolated_data.groupby('Angle').first().reset_index()

# Set up the output CSV file path
output_csv_path = r'C:\Users\mohammed.fawwaaz\OneDrive - City of Cincinnati\Documents\GitHub\WOkring\Output\crossSection.csv'  # Replace with the desired output path and filename

# Save the DataFrame to the output CSV file
first_row_per_angle.to_csv(output_csv_path, index=False)

print(f"First corresponding data row for each unique angle saved to: {output_csv_path}")


os.remove(r'C:\Users\mohammed.fawwaaz\OneDrive - City of Cincinnati\Documents\GitHub\WOkring\Output\sorted_interpolated_points.csv')
os.remove(r'C:\Users\mohammed.fawwaaz\OneDrive - City of Cincinnati\Documents\GitHub\WOkring\Output\interpolated_points.csv')
