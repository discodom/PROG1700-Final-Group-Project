
#CHANGE PLACEHOLDERS BEFORE IMPLEMENTATION!!!!
RECORDS = {
    "Patients": "data/PatientMaster.txt",
    "Doctors":"data/DoctorDetails.csv",
    "Appointments":"data/AppointmentMaster.txt",
}

def rec_imp(file_path):
    try: 
        with open(file_path, 'r') as file:
            records = []
            for line in file:
                line = line.strip()
                if line:
                    records.append(line)
            return records
    except FileNotFoundError:
        print(f"File '{file_path}' not found.")
        return []
    
def rec_ser(records):
    word = input("Search for:").strip().lower()
    if not word:
        print("Please enter a search term.")
        return []
    
    match_record = []
    for i in range(len(records)):
        if word in records[i].lower():
            match_record.append(i)
            print(records[i])
    if len(match_record) == 0:
        print("Could not find a matching record.")
    return match_record

def record_choose(records):
    matches = rec_ser(records)
    if len(matches) == 0:
        return None
    choice = input("What record?").strip()
    if not choice.isdigit():
        print("Invalid input. Please enter a number.")
        return None
    number = int(choice)
    if number < 1 or number > len(matches):
        print("Invalid choice. Please select a valid record number.")
        return None
    return matches[number - 1]

def rec_mod(records, location):
    newln = input("Enter the record, with updated information. Don't forget to use commas.:").strip()
    if newln != "":
        records[location] = newln 

def rec_del(records, location):
    conf=input("Are you sure you want to permenently delete this record? (y/n):").strip().lower()
    if conf == "y":
        records.pop(location)
        print("The record was deleted successfully.")
    else: 
        print("Nothing has been changed.")

def rec_save(file_path, records):
    file = open(file_path, 'w')
    for line in records:
        file.write(line + '\n')
    file.close()

def menu():
    print("1. Search")
    print("2. Modify Records")
    print("3. Delete Records")
    choice = input("Please choose an option (1-3):").strip()
    print("1. Patients")
    print("2. Doctors")
    print("3. Appointments")
    type_choice = input("What record type?(1-3):").strip()
    if choice not in ["1", "2", "3"]:
        print("Invalid choice. Please select a valid option.")
        return
    if type_choice not in ["1", "2", "3"]:
        print("Invalid choice. Please select a valid record type.")
        return
    if type_choice == "1":
        file_path = RECORDS["Patients"]
    elif type_choice == "2":
        file_path = RECORDS["Doctors"]
    elif type_choice == "3":
        file_path = RECORDS["Appointments"]
    records = rec_imp(file_path)
   
    if choice == "1":
        rec_ser(records)
        return
    
    position = record_choose(records)
    if position is None:
        return
    
    if choice == "2":
        rec_mod(records, position)
    else:
        rec_del(records, position)
    rec_save(file_path, records)
            
           

                