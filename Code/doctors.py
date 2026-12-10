# Daniel Bondy-Diaz
# W0512100
""" This program's purpose is to create a doctor management system for a clinic. The system should
allow users to manage the following information: doctor's full name, specialty, contact number, and available days in each
record."""
# 2026/11/30
# --------------------------------------------------------------------------------------

def create_doctor_system(): # Creating record system file if it does not exist.

    FILE_NAME = 'DoctorsDetail.csv'

    try:
        with open(FILE_NAME, 'x') as x_file: # Creates patient records file.
            print('----- Records file created. -----')
    except FileExistsError:
        print('----- Remember: DoctorsDetail.csv already exists. -----\n') # This is not intended to stop the program, just to inform the user.
    except Exception:
        print('----- Something went wrong! Please try again. -----')