#Oz Morris
#W0537546
"""Program Purpose: The purpose of this program is to create an appointment scheduling system for a clinic. 
The system allows patients to schedule appointments based on specialty and availability.
"""

import csv

def create_appointment_master(): #creating the appointment master file if it doesnt already exist
    try:
        with open('data/AppointmentMaster.txt','x') as create_file:
            print("------Appointment Master File Created Successfully------")
    except FileExistsError:
        print("------Appointment Master File Already Exists------")
    except Exception:
        print("------An Error Occured, Please Try Again!------")

def create_appointment(patient_name,doctor_name,appointment_date):
    new_appointment=(patient_name+", "+doctor_name+", "+appointment_date+"\n")
    with open('data/AppointmentMaster.txt','a') as file_stream:
        file_stream.write(new_appointment)
        print("------Appointment Created Successfully!------")

def doctor_input_check(): 
    while True:
        doctor_check=input("Please enter the name of the doctor or type of specialist you would like to see...\n").strip()
        if not doctor_check:
            print("Input cannot be empty! Please try again...\n")
            continue
        elif not doctor_check.replace(' ','').isalpha():
            print("Input can only contain letters! (No numbers or special characters.) Please try again...\n")
            continue
        return doctor_check

def doctor_availabilty():
    doctor_input=doctor_input_check()
    read_file=csv.reader(open('data/DoctorsDetails.csv','r'))
    for line in read_file:
        if doctor_input in line['Full Name'] or line['Specialty']:
            print(f"Dr.{line['Full Name']} the {line['Specialty']} specialist is available during {line['Address']}")
            return line['Availability'],line['Full Name']

def check_doctor_available(doctor_name):
    while True:
        user_date=input("On which day would you like your appointment?\n").strip()
        read_file=csv.reader(open('data/DoctorsDetails.csv','r'))
        for line in read_file:
            if (user_date in line['Availability']) and (line['Full Name']==doctor_name):
                print(f"Dr.{doctor_name} will be available on {user_date}.")
                return user_date
            else:
                print(f"Dr.{doctor_name} will not be available on {user_date}, please try again...\n")


#------main section------
def appointment_menu():

    while True:
        patient_name=input("Please enter the name of the patient you would like to book for").strip()
        if not patient_name:
            print("Patient name cannot be empty! Please try again...\n")
            continue
        elif not patient_name.replace(' ','').isalpha():
            print("Patient name can only contain letters! (No numbers or special characters.) Please try again...\n")
            continue
        else:
            break
    
    availabilty,doctor_name=doctor_availabilty()
    appointment_date=check_doctor_available(doctor_name)
    create_appointment(patient_name,doctor_name,appointment_date)
    print(f"{patient_name}, your appointment with Dr.{doctor_name} is on {appointment_date}, see you then!")
    return