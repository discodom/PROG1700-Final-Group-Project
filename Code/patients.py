# Daniel Bondy-Diaz
# W0512100
""" This program's purpose is to create a patient management system for a clinic. The system should
allow users to manage the following information: name, age, address, contact number, birth date for each
record."""
# 2026/11/30
# --------------------------------------------------------------------------------------

from datetime import datetime # Library for date validation.

# ============================== Defining Functions ===========================================================================

def create_patient_system(): # Creating record system file if it does not exist.
# Moved the file inside data folder -Dom
    FILE_NAME = 'data/PatientMaster.txt'

    try:
        with open(FILE_NAME, 'x') as x_file: # Creates patient records file.
            print('----- Records file created. -----')
    except FileExistsError:
        print('----- Remember: PatientMaster.txt already exists. -----\n') # This is not intended to stop the program, just to inform the user.
    except Exception:
        print('----- Something went wrong! Please try again. -----')

def append_record(info, value): # Takes patient info name, patient info value as parameters.

    FILE_NAME = 'data/PatientMaster.txt'

    try:
        with open(FILE_NAME, 'a') as file: # Opening in append mode so as to not overwrite file contents.

            # ---- USE .SEEK() METHOD HERE?? Look into a way to seperate each record... -----

            file.write(f'{info}: {value}\n')
    except Exception:
        print('Something went wrong, please try again.')

def date_format(): # Validates date input using datetime library.
    while True:
        print("Enter patient date of birth (e.g. 'YYYY-MM-DD'):")
        birth_date = input().strip()

        if birth_date == '0':
            print('Exiting patient creation...')
            return
        else:
            try:
                formatted = datetime.strptime(birth_date, "%Y-%m-%d").date()
                return formatted
            except ValueError:
                print('Invalid date format. Please try again')
                continue

def address_format(): # Validates address input. Because addresses contain letters, numbers, and special characters, anything is valid.
    while True:
        print("Enter patient address: (e.g. '393 Sunset Rd.)")
        address = input().strip()

        if address == '0':
            print('Exiting patient creation...')
            return
        elif address == '':
            print('Address cannot be empty. Please try again.')
            continue
        else:
            return address

def phone_format(): # Validates phone input.
    while True:
        print("Enter patient contact number (e.g. '012-345-6789'):")
        phone_number = input().strip()

        if phone_number == '0':
            print('Exiting patient creation...')
            return
        elif phone_number == '':
            print('Contact number cannot be empty. Please try again.')
            continue
        elif not phone_number.replace('-', '').isdigit():
            print('Contact number must contain only digits and dashes. Please try again.')
            continue
        else:
            return phone_number
def age_format(): # Validates age input.
    while True:
        print("Enter patient age (e.g. '20'):")
        age = input().strip()

        if age == '0':
            print('Exiting patient creation...')
            return
        elif not age.replace(' ','').isdigit():
            print('Age must be numeric.')
            continue
        else:
            return age

def name_format(): # Validates name input.
    while True:
        print('Enter patient full name (no special characters):')
        name = input().strip()

        if name == '0':
            print('Exiting patient creation...')
            return
        elif name == '':
            print('Name field cannot be empty.')
            continue
        elif not name.replace(' ','').isalpha():
            print('Name must be alphabetical. Please try again.')
            continue
        else:
            return name
# ================================== Creating Patient Records ======================================================================
def create_patient_record(): # Continously creating a new patient record until user decides to stop.
# fixed issue with wrong grammar - Dom
    print('*Note: Information is saved as its entered; cancelling patient creation does not cancel data writing to the file.')

    while True: # Validation loop for record creation prompt.

        print('Would you like to create a new patient record? (Y/N)')
        new_patient = input().upper().strip()

        if new_patient == '':
            print('Input cannot be empty. Please try again.')
            continue
        elif new_patient not in ['Y', 'N']:
            print('Invalid input. Please enter "Y" or "N".')
            continue
        elif new_patient == 'N':
            print('Exiting patient record creation...')
            return
        while True: # Nested validation loop for patient record creation.

            print('*To cancel patient creation, type "0" at any prompt.\n')

            name = name_format()
            print(f'Name: {name}')
            append_record('Name', name)

            age = age_format()
            print(f'Age: {age}')
            append_record('Age', age)

            # Assigning address_format return value to a variable, printing and appending patient address value.
            address = address_format() 
            print(f'Address: {address}')
            append_record('Address', address)

             # Assigning phone_format return value to a variable, printing and appending patient phone value.
            phone_number = phone_format()
            print(f'Contact Number: {phone_number}')
            append_record('Phone', phone_number)

            birth_date = date_format()
            print(f'Date of birth: {birth_date}')
            append_record('Date of birth', birth_date)

            print('----- Patient record created successfully. -----\n')
            break
