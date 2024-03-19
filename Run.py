import subprocess

# Define the lines of code you want to run
code_lines = [
    "echo Hello, world!",
    "pip install pandas",  # Equivalent to 'ls -l' in Windows
    "pip install numpy",
    "pip install scipy",
    "pip install openpyxl",
    "pip install matplotlib",
    "pip install shapely",
    "pip install matplotlib"
]

# Write the commands to a batch script
with open("commands.bat", "w") as f:
    for code_line in code_lines:
        f.write(code_line + "\n")

# Open a new terminal window and run the batch script
terminal_process = subprocess.Popen(["start", "cmd", "/k", "commands.bat"], shell=True)

# Close the terminal window
terminal_process.terminate()

# List of Python scripts to run in order
scripts = ['Cleanup.py', 'Separation.py', 'interpolation.py', 'Minimum.py', 'Measure.py']

# Iterate over the scripts and execute them one by one
for script in scripts:
    script_path = f'Code\\{script}'  # Construct the full path to the script
    subprocess.run(['python', script_path])

# Close the terminal window
terminal_process.terminate()
