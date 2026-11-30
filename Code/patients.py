# Daniel Bondy-Diaz
# W0512100
""" This program's purpose is to create a patient management system for a clinic. The system should
allow users to manage the following information: name, age, address, contact number, birth date for each
record."""
# 2026/11/30
# --------------------------------------------------------------------------------------

# Initializing global variables for common values across functions.
FILE_NAME = 'PatientMaster.txt'

# To be assigned user input()
patient_name = ''
age = ''
address = ''
phone_number = ''
birth_date = ''

def create_patient_system(): # Creating record system if it does not exist.
    global file_name

    file_created = True

    try:
        with open(FILE_NAME, 'x') as x_file:
            pass
        file_created = True
        print('Records file created.')
    except FileExistsError:
        file_created = False
        print('PatientMaster.txt already exists.')
    except Exception:
        print('Something went wrong! Please try again.')
