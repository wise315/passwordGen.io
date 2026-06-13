"""import os

current_directory = os.getcwd()

print(f"My current working directory is: {current_directory}")"""

from pathlib import Path

# Get the current working directory
current_directory = Path.cwd()

# Print the result
print(f"My current working directory is: {current_directory}")