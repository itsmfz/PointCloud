import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from shapely.geometry import Polygon, LineString

def main():
    # Replace 'your_file_path.csv' with the actual path to your CSV file
    csv_file_path = r'C:\Users\mohammed.fawwaaz\OneDrive - City of Cincinnati\Documents\GitHub\WOkring\Output\crossSection.csv'

    # Read the CSV file into a DataFrame
    df = pd.read_csv(csv_file_path)

    # Extract X and Y coordinates
    points = df[['X', 'Y']].values

    # Create a Polygon from the points
    polygon = Polygon(points)

    # Calculate the area of the polygon
    area = polygon.area

    # Calculate the perimeter of the polygon
    perimeter = polygon.length

    # Set the origin coordinates (replace with your actual origin coordinates)
    origin_x, origin_y = 0, 0

    # Set up the plot for the first section
    fig, ax = plt.subplots(figsize=(10, 8))

    # Scatter plot for all points
    ax.scatter(df['X'], df['Y'], c='blue', s=5, marker='o', label='Points')

    # Plot the polygon outline
    x, y = polygon.exterior.xy
    plt.plot(x, y, 'k-', label='Polygon Area')

    # Annotate the area and perimeter
    ax.annotate(f'Area: {area:.2f}', xy=(0.05, 0.9), xycoords='axes fraction', fontsize=12, color='black')
    ax.annotate(f'Perimeter: {perimeter:.2f}', xy=(0.05, 0.85), xycoords='axes fraction', fontsize=12, color='black')

    # Plot the origin as a red dot
    plt.scatter(origin_x, origin_y, color='red', marker='o', s=50, label='Origin')

    # Set labels and title
    plt.xlabel('X-axis')
    plt.ylabel('Y-axis')
    plt.title('Surface with Polygon Area, Perimeter, and Origin')
    plt.legend()

    # Save the plot as a PNG file
    plt.savefig('polygon_plot.png')

    # Close the plot to prevent displaying it
    plt.close()

    # Set up the plot for the second section
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 16))

    # Create a Shapely Polygon from the DataFrame points
    polygon = Polygon(df[['X', 'Y']].values).buffer(0)

    # Calculate the centroid of the polygon
    centroid = polygon.centroid

    # Find the convex hull of the polygon
    convex_hull = polygon.convex_hull

    # Create a LineString along the X-axis
    x_line = LineString([(convex_hull.bounds[0], centroid.y), (convex_hull.bounds[2], centroid.y)])

    # Create a LineString along the Y-axis
    y_line = LineString([(centroid.x, convex_hull.bounds[1]), (centroid.x, convex_hull.bounds[3])])

    # Find intersections of the lines with the polygon
    x_intersection = convex_hull.intersection(x_line)
    y_intersection = convex_hull.intersection(y_line)

    # Calculate the height and width based on the intersections
    height = x_intersection.length if x_intersection.is_empty else convex_hull.bounds[3] - convex_hull.bounds[1]
    width = y_intersection.length if y_intersection.is_empty else convex_hull.bounds[2] - convex_hull.bounds[0]

    # Scatter plot for all points after translation
    ax1.scatter(df['X'], df['Y'], c='blue', s=5, marker='o', label='Points')

    # Plot the origin (now at the centroid) as a red dot
    ax1.scatter(centroid.x, centroid.y, color='red', marker='o', s=50, label='Origin (Centroid)')

    # Plot the lines along the X-axis and Y-axis
    ax1.plot(x_line.xy[0], x_line.xy[1], '--', color='green', label='Width Line')
    ax1.plot(y_line.xy[0], y_line.xy[1], '--', color='orange', label='Height Line')

    # Annotate the height and width outside the graph
    ax1.annotate(f'Width: {height:.2f} units', xy=(1.05, 0.7), xycoords='axes fraction', fontsize=12, color='black')
    ax1.annotate(f'Height: {width:.2f} units', xy=(1.05, 0.65), xycoords='axes fraction', fontsize=12, color='black')

    # Set labels and title for the first plot
    ax1.set_xlabel('X-axis')
    ax1.set_ylabel('Y-axis')
    ax1.set_title('Surface with Shifted Origin, Dimensions, and Marked Lines')
    ax1.legend()

    # Create a new Polygon from the adjusted points
    polygon_adjusted = Polygon(df[['X', 'Y']].values)

    # Calculate the area of the adjusted polygon
    area_adjusted = polygon_adjusted.area

    # Calculate the perimeter of the adjusted polygon
    perimeter_adjusted = polygon_adjusted.length

    # Scatter plot for all points
    ax2.scatter(df['X'], df['Y'], c='blue', s=5, marker='o', label='Points')

    # Plot the adjusted polygon outline
    x, y = polygon_adjusted.exterior.xy
    ax2.plot(x, y, 'k-', label='Adjusted Polygon Area')

    # Plot the centroid as a red dot
    ax2.scatter(0, 0, color='red', marker='o', s=50, label='Adjusted Origin (Centroid)')

    # Annotate the adjusted area and perimeter outside the image
    ax2.annotate(f'Area (Adjusted): {area_adjusted:.2f}', xy=(1.05, 0.9), xycoords='axes fraction', fontsize=12, color='black')
    ax2.annotate(f'Perimeter (Adjusted): {perimeter_adjusted:.2f}', xy=(1.05, 0.85), xycoords='axes fraction', fontsize=12, color='black')

    # Set labels and title for the second plot
    ax2.set_xlabel('X-axis')
    ax2.set_ylabel('Y-axis')
    ax2.set_title('Surface with Adjusted Polygon Area, Perimeter, and Origin')
    ax2.legend()

    # Show the plots
    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    main()
