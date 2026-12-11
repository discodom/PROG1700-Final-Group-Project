# Daniel Bondy-Diaz
# W0512100
""" This program's purpose is to create a doctor management system for a clinic. The system should
allow users to manage the following information: doctor's full name, specialty, contact number, and available days in each
record."""
# 2026/11/30
# --------------------------------------------------------------------------------------

import csv

def create_doctor_system(): # Creating record system file if it does not exist.

    FILE_NAME = 'data/DoctorsDetails.csv'

    try:
        with open(FILE_NAME, 'x') as x_file: # Creates doctor records file.
            print('----- Records file created. -----')
    except FileExistsError:
        print('----- Remember: DoctorsDetail.csv already exists. -----\n') # This is not intended to stop the program, just to inform the user.
    except Exception:
        print('----- Something went wrong! Please try again. -----')

def append_record(info, value): # e.g. (Name: 'Joe') Their values can be found in the function call's arguments - see create_patient_record().

    FILE_NAME = 'data/DoctorDetails.csv'

    # try:
    with open(FILE_NAME, 'a', newline='') as file: # Opening in append mode so as to not overwrite file contents.

        file_writer = csv.writer(file)

        file_writer.write(f'{info}: {value}\n') # To be used when append_record() is called.
    # except Exception:
    #     print('Something went wrong, please try again.')

def doctor_name_format():
    while True:
        print('Enter practitioner full name (no special characters):')
        doctor_name = input().strip()

        if doctor_name == '0':
            return
        elif doctor_name == '':
            print('Practitioner name cannot be empty ')
            continue
        elif not doctor_name.replace(' ', '').isalpha():
            print('Name must be alphabetical, please try again.')
            continue
        return doctor_name
    

def specialty_format(): # Initiating and validating specialty input.
    while True:
        print('Enter practitioner specialty (no special characters):')
        doctor_specialty = input().strip()

        if doctor_specialty == '0':
            return
        elif doctor_specialty == '':
            print('Specialty is a required field, please enter a value.')
        elif not doctor_specialty.replace(' ','').isalpha():
            print('Specialty must be alphabetical, please try again.')
        return doctor_specialty

def doctor_phone_number():
    while True:
        print("Enter practitioner contact number (e.g. '012-345-6789'):")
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
        return phone_number

def doctor_available():
    availability = []
    days = ['Mon.','Tues.','Wed.','Thurs.','Fri.']

    # ask user to choose day of the week and 
    print('1.) Mon.')
    print('2.) Tues.')
    print('3.) Wed.')
    print('4.) Thurs.')
    print('5.) Fri.')

    while True:
        print('Enter practitioner availability (1-5):')

        day_input = input().strip()

        # Availability input validations
        if day_input == '':
            print('Availability is a required field. Please try again.')
            continue

        if not day_input.isnumeric():
            print('Value must be numeric.')

        if len(day_input) > 1:
            print('Value cannot exceed one number. Please try again.')

        if day_input not in['1','2','3','4','5']:
            print('Please choose a listed option.')


        if day_input in['1','2','3','4','5']:
            # pop corresponding index from days into availability
            if day_input == '1':
                availability.append(days.pop(0)) 
            elif day_input == '2':
                availability.append(days.pop(1)) 
            elif day_input == '3':
                availability.append(days.pop(2))
            elif day_input == '4':
                availability.append(days.pop(3))
            else:
                availability.append(days.pop(4))
    
    # availability.join()
    availability = availability.join()

        # Catch KeyError, IndexError, Exception


# ================================== Creating Doctor Records ======================================================================
def create_doctor_record():
    
    print('*Note: Information is saved as its entered; cancelling patient creation does not cancel data writing to the file.')

    while True: # Validation loop for doctor record creation prompt.

        print('Would you like to create a new patient record? (Y/N)') # Confirmation is revisited every loop.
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

            # Formatting user input into .
            name = doctor_name_format()
            print(f'Name: {name}')
            append_record('Name', name) 

            specialty = specialty_format()
            print(f'Age: {specialty}')
            append_record('Age', specialty)

            phone = doctor_phone_number()
            print(f'Contact Number: {phone}')
            append_record('Phone', phone)

            available = doctor_available()
            print(f'Address: {available}')
            append_record('Address', available)

            print('----- Patient record created successfully. -----\n')
            break
create_doctor_record()