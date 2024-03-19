import math
import csv
import os
from openpyxl import Workbook

def calculate_cross_sectional_value(angle, distance):
    angle_rad = math.radians(angle)
    return distance * math.cos(angle_rad)

def calculate_minimum_distance(angle, distance):
    return distance * math.sin(math.radians(angle))

# Replace 'your_file_path.csv' with the actual path to your CSV file
file_path = r'C:\Users\mohammed.fawwaaz\OneDrive - City of Cincinnati\Documents\GitHub\WOkring\Output\Data_Final.csv'

# Read CSV file and process lidar data
angle_arrays = [[]]
current_array_index = 0

with open(file_path, 'r') as csv_file:
    csv_reader = csv.DictReader(csv_file)
    prev_angle = None

    for index, row in enumerate(csv_reader):
        angle = float(row['angle'])  # Replace 'angle' with the actual column name in your CSV file
        x = float(row['x'])  # Replace 'x' with the actual column name in your CSV file
        y = float(row['y'])  # Replace 'y' with the actual column name in your CSV file
        distance = float(row['distance'])  # Replace 'distance' with the actual column name in your CSV file

        # Check if the next angle is smaller than the current angle
        # and the difference between them is greater than 10
        if prev_angle is not None and angle < prev_angle and prev_angle - angle > 10:
            # Move to a new array when the condition is met
            angle_arrays.append([])
            current_array_index += 1

        # Append a tuple with array number, x, y, angle, distance to the array
        angle_arrays[current_array_index].append((current_array_index + 1, x, y, angle, distance))
        prev_angle = angle

# Create a new Excel workbook and add a worksheet
wb = Workbook()
ws = wb.active

# Write headers to the worksheet
headers = ['iteration', 'x', 'y', 'angle', 'distance']
ws.append(headers)

# Write data to the worksheet
for i, angle_array in enumerate(angle_arrays):
    for iteration, x, y, angle, distance in angle_array:
        ws.append([iteration, x, y, angle, distance])

# Save the Excel workbook
result_file_path = r'C:\Users\mohammed.fawwaaz\OneDrive - City of Cincinnati\Documents\GitHub\WOkring\Output\result_data.xlsx'
wb.save(result_file_path)

print(f"Result data saved to {result_file_path}")

os.remove(r'C:\Users\mohammed.fawwaaz\OneDrive - City of Cincinnati\Documents\GitHub\WOkring\Output\Data_Final.csv')
