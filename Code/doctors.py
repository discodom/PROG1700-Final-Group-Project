# Daniel Bondy-Diaz
# W0512100
""" This program's purpose is to add searchable information records attached to each doctor for a clinic. 
This is in conjunction with other programs to create a management system.
The program should allow users to manage the following information: doctor's full name, specialty, contact number, and available days in each
record."""
# 2026/11/30
# --------------------------------------------------------------------------------------

import csv

# ============================== Defining Functions ===========================================================================

def create_doctor_system(): # Creating record system file if it does not exist. To be called in menu.py alongside create_doctor_record().

    FILE_NAME = 'data/DoctorDetails.csv'

    try:
        with open(FILE_NAME, 'x') as x_file: # Creates doctor records file.
            print('----- Records file created. -----')
    except FileExistsError:
        print('----- Remember: DoctorsDetail.csv already exists. -----\n') # This is not intended to stop the program, just to inform the user.
    except Exception as e:
        print(f'Unexpected Error: {e}')

# --------------------------------------------------------------------------------------------------------------------------------------------------

def append_record(info, value): # e.g. (Name: 'Joe') Their values can be found in the function call's arguments - see create_doctor_record().

    FILE_NAME = 'data/DoctorDetails.csv'

    try:
        with open(FILE_NAME, 'a', newline='') as file: # Opening in append mode so as to not overwrite file contents.

            file.write(f'{info}: {value}\n') # Writes the line to the file, same format as patients.py.
    except Exception as e:
        print(f'Unexpected Error: {e}')

# --------------------------------------------------------------------------------------------------------------------------------------------------

def doctor_name_format(): # Accepting and validating name input.
    while True:
        print('Enter practitioner full name (no special characters):')
        doctor_name = input().strip()

        if doctor_name == '0':
            break
        elif doctor_name == '':
            print('Practitioner name cannot be empty ')
            continue
        elif not doctor_name.replace(' ', '').isalpha():
            print('Name must be alphabetical, please try again.')
            continue
        return doctor_name
    
    if doctor_name == '0': # Fulfills exit command within validation loop.
        print('Exiting record creation...')
        exit()
    
# --------------------------------------------------------------------------------------------------------------------------------------------------

def specialty_format(): # Accepting and validating specialty input.
    while True:
        print('Enter practitioner specialty (no special characters):')
        doctor_specialty = input().strip()

        if doctor_specialty == '0':
            break
        elif doctor_specialty == '':
            print('Specialty is a required field, please enter a value.')
        elif not doctor_specialty.replace(' ','').isalpha():
            print('Specialty must be alphabetical, please try again.')
        return doctor_specialty
    
    if doctor_specialty == '0':
        print('Exiting record creation...') # Fulfills exit command within validation loop.
        exit()
    
# --------------------------------------------------------------------------------------------------------------------------------------------------

def doctor_phone_number(): # Validating phone input.
    while True:
        print("Enter practitioner contact number. Must be 12 characters. (e.g. '012-345-6789'):")
        phone_number = input().strip()

        if phone_number == '0':
            print('Exiting doctor creation...')
            break
        elif phone_number == '':
            print('Contact number cannot be empty. Please try again.')
            continue
        elif not phone_number.replace('-', '').isdigit():
            print('Contact number must contain only digits and dashes. Please try again.')
            continue
        elif len(phone_number) != 12:
            print('Phone must be 12 characters.')
            continue
        elif '-' not in phone_number:
            print("Phone number must contain hyphens.")
            continue
        return phone_number
    
    if phone_number == '0': # Fulfills exit command within validation loop.
        print('Exiting record creation...')
        exit()

# --------------------------------------------------------------------------------------------------------------------------------------------------

def doctor_available(): # Allows the user to attach specific days of the week to the record.
    availability = []
    days = {
        1: 'Mon.',
        2: 'Tues.',
        3: 'Wed.',
        4: 'Thurs.',
        5: 'Fri.'
    }

    print('0.) Finish ')
    print('1.) Monday')
    print('2.) Tuesday')
    print('3.) Wednesday')
    print('4.) Thursday')
    print('5.) Friday')
    
    while True:
        print("Enter practitioner availability ('1-5'; type '0' to finish record creation):")

        day_input = input().strip()

        # Validating user inputs, ensuring they can only choose what's displayed
        if day_input == '':
            print('Availability is a required field. Please try again.')
            continue

        if not day_input.isnumeric():
            print('Value must be numeric.')
            continue

        if len(day_input) > 1:
            print('Value cannot exceed one number. Please try again.')
            continue

        if day_input not in['0', '1', '2', '3', '4', '5']:
            print('Please choose a listed option.')
            continue

        if day_input == '0':
            print('Exiting record creation...')
            break

        day_input = int(day_input) # Converting to int for key:value pair retrieval
        
        # append user input index from 'days' into 'availability' list.
        if days[day_input] in availability:
            print(f'{days[day_input]} has already been added to the record.')

        availability.append(days[day_input])
        print(f'{days[day_input]} has been added to the record.')
        print(f'Practitioner Schedule: {availability}')

        if len(availability) == 5:
            print('Max availability reached.')
            break

    if day_input == '0': # Fulfills exit command within validation loop.
        print('Finishing record creation...')
        return ', '.join(availability)
    return ', '.join(availability)


# ================================== Creating Doctor Records ======================================================================
def create_doctor_record(): # Calls all previous functions, creates a mini-menu.
    
    print('*Note: Information is saved as its entered; cancelling doctor record creation does not cancel data writing to the file.\n')

    while True: # Validation loop for doctor record creation prompt.

        print('Would you like to create a new practitioner record? (Y/N)') # Confirmation is revisited every loop.
        new_doctor = input().upper().strip()

        if new_doctor == '':
            print('Input cannot be empty. Please try again.')
            continue
        elif new_doctor not in ['Y', 'N']:
            print('Invalid input. Please enter "Y" or "N".')
            continue
        elif new_doctor == 'N':
            print('Exiting practitioner record creation...')
            return
        while True: # Nested validation loop for doctor record creation.

            print('*To cancel practitioner record creation, type "0" at any prompt.\n')

            # Combining input/validations from all functions.
            name = doctor_name_format()
            print(f'Name: {name}')
            append_record('Full Name', name)

            specialty = specialty_format()
            print(f'Specialty: {specialty}')
            append_record('Specialty', specialty)

            phone = doctor_phone_number()
            print(f'Contact Number: {phone}')
            append_record('Phone', phone)

            available = doctor_available()
            print(f'Availability: {available}')
            append_record('Availability', available)

            print('----- Practitioner record created successfully. -----\n')
            break # Returns user to the main menu.
