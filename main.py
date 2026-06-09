# Import modules required for file operations

import os
import shutil
import csv
# Function to read text file

def read_text_file():

    try:
        with open("input/sample.txt", "r") as file:

            content = file.read()

            print("\n----- TEXT FILE CONTENT -----")
            print(content)

    except FileNotFoundError:
        print("Text file not found!")

    except Exception as e:
        print("Error:", e)

def write_text_file():

    try:

        with open("output/result.txt", "w") as file:

            file.write(
                "Python File Automation Project Completed Successfully"
            )

        print("\nresult.txt created successfully")

    except Exception as e:
        print("Error:", e)

def read_csv_file():

    try:

        with open("input/students.csv", "r") as file:

            reader = csv.reader(file)

            print("\n----- CSV DATA -----")

            for row in reader:
                print(row)

    except FileNotFoundError:
        print("CSV file not found!")

    except Exception as e:
        print("Error:", e)

def rename_file():

    try:

        old_name = "output/result.txt"

        new_name = "output/final_report.txt"

        os.rename(old_name, new_name)

        print("\nFile renamed successfully")

    except FileNotFoundError:
        print("File not found!")

    except Exception as e:
        print("Error:", e)

def move_file():

    try:

        source = "output/final_report.txt"

        destination = "archive/final_report.txt"

        shutil.move(source, destination)

        print("\nFile moved successfully")

    except FileNotFoundError:
        print("File not found!")

    except Exception as e:
        print("Error:", e)

def delete_file():

    try:

        file_path = "archive/final_report.txt"

        os.remove(file_path)

        print("\nFile deleted successfully")

    except FileNotFoundError:
        print("File not found!")

    except Exception as e:
        print("Error:", e)

print("===== FILE AUTOMATION SYSTEM =====")

read_text_file()

write_text_file()

read_csv_file()

rename_file()

move_file()

delete_file()

print("\nProject Completed Successfully")