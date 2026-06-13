import csv
import os
"""# The data we want to write (a list of lists)
data_to_write = [
    ['Name', 'Age', 'Department'],
    ['Ada', 25, 'Engineering'],
    ['Obi', 30, 'Admin'],
    ['Ngozi', 28, 'Customer Care']
]

# Open the file in 'w' (write) mode
# newline='' prevents extra blank lines between rows on some operating systems
with open("employees.cvs", mode='w', newline="") as file:
    writer = csv.writer(file)
    
    # Write all the rows at once
    writer.writerows(data_to_write)
    
print("New CSV file created successfully!")

# The new single row of data we want to add
new_employee = ["Chidi", 45, 'Driver']

# Open the same file, but this time in 'a' (append) mode
with open('employees.csv', mode='a', newline="") as file:
    writer = csv.writer(file)
    
    #write just thr single new row
    writer.writerow(new_employee)
    
print("New data appended successfully!")"""

filename = input("Enter the name of the csv file (e.g., data.csv): ")

# Check if the file already exists in our current directory
file_exists = os.path.isfile(filename)

if file_exists:
    print("File existing")
else:
    print("File does not exist. Create file")

# b. Prompt the user for their information
name = input("Enter your name: ")
age = input("Enter your age: ")
gender = input("Enter your gender: ")
job = input("Enter your job description: ")

# c. Open the file and write the information
# We use mode='a' (Append) so we don't accidentally erase old data!
with open(filename, mode='a', newline='') as csv_file:
    # Create a writer object that knows how to format CSVs
    writer = csv.writer(csv_file)
    
    # If the file is brand new, we must write the headers first
    if not file_exists:
        writer.writerow(["name", "age", "gender", "job"])
        
    # Write the user's actual data as a new row
    writer.writerow([name, age, gender, job])

# d. Final success message
print("Information successfully written to the CSV file")

