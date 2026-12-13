#Oz Morris
#W0537546
"""Program Purpose: The purpose of this program is to create an appointment scheduling system for a clinic. 
The system allows patients to schedule appointments based on specialty and availability.
"""

import csv #import csv so the DoctorDetails.csv file can be properly accessed

def create_appointment_master(): #creating the appointment master file if it doesnt already exist
    try:
        with open('/data/AppointmentMaster.txt','x') as create_file:
            print("------Appointment Master File Created Successfully------")
    except FileExistsError: #file exists error occurs when a program attempts to create a file that already exists
        print("------Appointment Master File Already Exists------") #show error message to user so they understand what occured without complicated language
    except Exception:
        print("------An Error Occured, Please Try Again!------")

def create_appointment(patient_name,doctor_name,appointment_date): #adds the new appointment information to the master file
    new_appointment=(patient_name+", "+doctor_name+", "+appointment_date+"\n") #formatted so the data is appended correctly
    with open('data/AppointmentMaster.txt','a') as file_stream:
        file_stream.write(new_appointment)
        print("------Appointment Created Successfully!------")

def doctor_input_check(): #checks the users input for syntax errors
    while True: #use while true to loop the function until doctor check is successful
        doctor_check=input("Please enter the name of the doctor or type of specialist you would like to see...\n").strip()
        if not doctor_check: #checks if input is empty
            print("Input cannot be empty! Please try again...\n") #displays error message to user
            continue #repeats loop
        elif not doctor_check.replace(' ','').isalpha(): #replace blank spaces with nothing so no errors occur when isalpha checking
            print("Input can only contain letters! (No numbers or special characters.) Please try again...\n")
            continue
        else:
            return doctor_check #return user input so it can be used within other functions as a variable

def doctor_availabilty(): #shows the availabilty for doctors that fit the user given criteria
    doctor_input=doctor_input_check()
    read_file=csv.DictReader(open('/data/DoctorDetails.csv','r')) #csv.DictReader gives the program the ability to properly read the dictionaries in the csv file
    for line in read_file: #checks all lines for given input
        if doctor_input in line['Full Name'] or line['Specialty']: #check for both name and specialty since the user is given the option to input either of them
            print(f"Dr.{line['Full Name']} the {line['Specialty']} specialist is available during {line['Availability']}") #display doctors name, doctor specialty, and the doctors availabilty
            return line['Availability'],line['Full Name']

def check_doctor_available(doctor_name): #checks if the requested doctor is available on the date given by the user
    while True:
        user_date=input("On which day would you like your appointment?\n").strip()
        read_file=csv.DictReader(open('/data/DoctorDetails.csv','r'))
        for line in read_file:
            if (user_date in line['Availability']) and (line['Full Name']==doctor_name): #checks only the availabilty of the requested doctor
                print(f"Dr.{doctor_name} will be available on {user_date}.")
                return user_date
            else:
                print(f"Dr.{doctor_name} will not be available on {user_date}, please try again...\n") #display error message to user and allow them to attempt again
                continue


#------main section------
def appointment_menu(): #main section that runs every other function in file

    while True:
        patient_name=input("Please enter the name of the patient you would like to book for").strip() #ask user for patient name to put on file
        if not patient_name:
            print("Patient name cannot be empty! Please try again...\n")
            continue
        elif not patient_name.replace(' ','').isalpha():
            print("Patient name can only contain letters! (No numbers or special characters.) Please try again...\n")
            continue
        else:
            break #if successful break from loop
    
    availabilty,doctor_name=doctor_availabilty()
    appointment_date=check_doctor_available(doctor_name)
    create_appointment(patient_name,doctor_name,appointment_date)
    print(f"{patient_name}, your appointment with Dr.{doctor_name} is on {appointment_date}, see you then!") #display the final result to the user and return them to the main menu
    return