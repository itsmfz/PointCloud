import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy.interpolate import interp1d

# Step 1: Load data from CSV
Data = pd.read_csv("/content/crossSection.csv")  # Update with your CSV file name/path

# Step 2: Calculate X and Y coordinates from angle and distance
Data['X'] = Data['Distance'] * np.cos(np.radians(Data['Angle']))
Data['Y'] = Data['Distance'] * np.sin(np.radians(Data['Angle']))

# Step 3: Sort the data based on Angle
Data = Data.sort_values(by='Angle')

# Step 4: Filter points where the distance between n and n+1 is less than or equal to 110
Filtered_Data = Data[(Data['Distance'].shift(-1) - Data['Distance']).abs() <= 80].copy()

# Step 5: Interpolate to create a smooth curve
F_x = interp1d(Filtered_Data['Angle'], Filtered_Data['X'], kind='cubic')
F_y = interp1d(Filtered_Data['Angle'], Filtered_Data['Y'], kind='cubic')

# Step 6: Generate points along the curve
Angles_new = np.linspace(Filtered_Data['Angle'].min(), Filtered_Data['Angle'].max(), 6000)  # Increased to 2000 points
X_new = F_x(Angles_new)
Y_new = F_y(Angles_new)

# Step 7: Plot the original data points and the curve
plt.scatter(Data['X'], Data['Y'], label='Original Data')
plt.plot(X_new, Y_new, "r--", label='Smoothed Curve')
plt.xlabel('X Axis Values')
plt.ylabel('Y Axis Values')
plt.title('Smoothed Curve Covering Filtered Data from CSV')
plt.legend()

# Step 8: Save the plot as a PNG file to a specific path
output_path = '/content/smoothed_curve.png'  # Replace with the desired output path and filename
plt.savefig(output_path)

# Close the plot to release resources
plt.close()

# Step 9: Save the smoothed path points into a CSV file
Smoothed_Path = pd.DataFrame({'X': X_new, 'Y': Y_new})
Smoothed_Path.to_csv("smoothed_path.csv", index=False)

# Step 10: Replicate the outline as new points
Replicated_Points = pd.DataFrame({'X': X_new, 'Y': Y_new})
Replicated_Points.to_csv("replicated_points.csv", index=False)

print("Replicated points saved to: replicated_points.csv")
