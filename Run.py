import subprocess
import os

# Get the directory of the current script
current_dir = os.path.dirname(__file__)

# Path to the folder containing Python scripts
scripts_dir = os.path.join(current_dir, 'Code')

# List of Python scripts to run in order
scripts = ['cleanUp.py', 'separation.py', 'interpolation.py', 'minimum.py', 'measure.py']

# Iterate over the scripts and execute them one by one
for script in scripts:
    script_path = os.path.join(scripts_dir, script)  # Construct the absolute path to the script
    subprocess.run(['python', script_path])

# List of commands to run in the terminal
code_lines = [
    "echo Hello, world!",
    "pip install pandas",
    "pip install numpy",
    "pip install scipy",
    "pip install openpyxl",
    "pip install matplotlib",
    "pip install shapely",
    "pip install pyarrow"
]

# Write the commands to a batch script
with open("commands.bat", "w") as f:
    for code_line in code_lines:
        f.write(code_line + "\n")

# Open a new terminal window and run the batch script
terminal_process = subprocess.Popen(["start", "cmd", "/k", "commands.bat"], shell=True)

# Close the terminal window
terminal_process.terminate()
