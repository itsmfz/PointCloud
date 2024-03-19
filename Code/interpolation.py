import pandas as pd
import numpy as np
from scipy.interpolate import griddata
import os

# Load data from Excel file
file_path = r'C:\Users\mohammed.fawwaaz\OneDrive - City of Cincinnati\Documents\GitHub\WOkring\Output\result_data.xlsx'  # Replace with the actual path to your Excel file
data = pd.read_excel(file_path)

# Extend the range of target angles to every half degree
target_angles = np.arange(0, 360, 0.5)

# Create an empty DataFrame for interpolated points
interpolated_df = pd.DataFrame()

# Iterate through each iteration
for iteration, group in data.groupby('iteration'):
    if len(group) > 1:  # Check if there's enough data for interpolation
        # Reset the index to avoid potential issues with the group index
        group = group.reset_index(drop=True)

        # Create a grid of angles for interpolation
        grid_angles = np.linspace(min(group['angle']), max(group['angle']), len(target_angles))

        # Interpolate X, Y, and Distance for each target angle
        interpolated_x = griddata(group['angle'], group['x'], grid_angles, method='linear')
        interpolated_y = griddata(group['angle'], group['y'], grid_angles, method='linear')
        interpolated_distance = griddata(group['angle'], group['distance'], grid_angles, method='linear')

        # Create a DataFrame for the interpolated points of the current iteration
        iteration_df = pd.DataFrame({
            'Iteration': iteration,
            'Angle': target_angles,
            'X': interpolated_x,
            'Y': interpolated_y,
            'Distance': interpolated_distance
        })

        # Append to the main DataFrame
        interpolated_df = pd.concat([interpolated_df, iteration_df], ignore_index=True)

# Use linear interpolation for missing values
interpolated_df = interpolated_df.interpolate(method='linear', limit_direction='both', limit_area='inside')

# Remove rows where 0 is found in 'Distance', 'X', or 'Y'
interpolated_df = interpolated_df[(interpolated_df[['Distance', 'X', 'Y']] != 0).all(axis=1)]

# Write the DataFrame to a CSV file
output_file_path = r'C:\Users\mohammed.fawwaaz\OneDrive - City of Cincinnati\Documents\GitHub\WOkring\Output\interpolated_points.csv'  # Replace with the desired output path and filename
interpolated_df.to_csv(output_file_path, index=False)

print(f"Interpolated data saved to: {output_file_path}")

# Remove the original Excel file
os.remove(file_path)

# Load the CSV file
csv_file_path = r'C:\Users\mohammed.fawwaaz\OneDrive - City of Cincinnati\Documents\GitHub\WOkring\Output\interpolated_points.csv'  # Replace with the actual path to your CSV file
interpolated_df = pd.read_csv(csv_file_path)

# Sort the DataFrame based on 'Iteration' and 'Angle' columns
sorted_df = interpolated_df.sort_values(by=['Iteration', 'Angle'])

# Save the sorted DataFrame back to a CSV file
sorted_file_path = r'C:\Users\mohammed.fawwaaz\OneDrive - City of Cincinnati\Documents\GitHub\WOkring\Output\sorted_interpolated_points.csv'  # Replace with the desired output path and filename
sorted_df.to_csv(sorted_file_path, index=False)

print(f"Sorted data saved to: {sorted_file_path}")
