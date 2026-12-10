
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
    while True:
        matches = rec_ser(records)
        if len(matches) == 0:
            again = input("Search again? (y/n):").strip().lower()
            if again != "y":
                return None
            continue

        while True:
            choice = input("What record? (number, or press Enter to search again):").strip()
            if choice == "":
                break  # back to the search step
            if not choice.isdigit():
                print("Invalid input. Please enter a number.")
                continue
            number = int(choice)
            if number < 1 or number > len(matches):
                print("Invalid choice. Please select a valid record number.")
                continue
            return matches[number - 1]

def rec_mod(records, location):
    newln = input("Enter the record, with updated information. Don't forget to use commas.:").strip()
    if newln != "":
        records[location] = newln 

def rec_del(records, location):
    conf=input("---Are you sure you want to permanently delete this record? (y/n):---").strip().lower()
    if conf == "y":
        records.pop(location)
        print("---The record has been deleted successfully.---")
    else: 
        print("---Nothing has been changed.---")

def rec_save(file_path, records):
    file = open(file_path, 'w')
    for line in records:
        file.write(line + '\n')
    file.close()

def group_patient_records(lines):
    records = []
    for line in lines:
        if line.startswith("Name: "):
            records.append([line])
        elif len(records) > 0:
            records[-1].append(line)
    return records


def find_patient_records(records, full_name):
    wanted = " ".join(full_name.split()).lower()
    matches = []
    for record in records:
        name_line = record[0]
        name = name_line[6:]
        name = " ".join(name.split()).lower()
        if name == wanted:
            matches.append(record)
    return matches


def search_patient_by_name(file_path):
    while True:
        word = input("Enter the patient's full name:").strip()
        if word == "":
            print("Please enter a full name.")
            again = input("Press Enter to try again, or Q to leave: ").strip().lower()
            if again == "q":
                return
            continue

        lines = rec_imp(file_path)
        records = group_patient_records(lines)
        matches = find_patient_records(records, word)
        count = len(matches)

        if count == 0:
            print("No patient found with that full name.")
            again = input("Press Enter to try again, or Q to leave: ").strip().lower()
            if again == "q":
                return
            continue

        if count == 1:
            for line in matches[0]:
                print(line)
        else:
            print("Error: " + str(count) + " patients share that full name.")
            for record in matches:
                for line in record:
                    print(line)
                print()
        return


def delete_patient_by_name(file_path):
    while True:
        word = input("Enter the patient's full name:").strip()
        if word == "":
            print("Please enter a full name.")
            again = input("Press Enter to try again, or Q to leave: ").strip().lower()
            if again == "q":
                return
            continue

        lines = rec_imp(file_path)
        records = group_patient_records(lines)
        matches = find_patient_records(records, word)
        count = len(matches)

        if count == 0:
            print("No patient found with that full name.")
            again = input("Press Enter to try again, or Q to leave: ").strip().lower()
            if again == "q":
                return
            continue

        break  # found something, so leave the loop

    if count > 1:
        print("Error: " + str(count) + " patients share that full name. Nothing was deleted.")
        for record in matches:
            for line in record:
                print(line)
            print()
        return

    for line in matches[0]:
        print(line)
    confirm = input("Are you sure you want to permanently delete this patient? (y/n):").strip().lower()
    if confirm != "y":
        print("Nothing has been changed.")
        return

    kept_lines = []
    for record in records:
        if record is not matches[0]:
            for line in record:
                kept_lines.append(line)
    rec_save(file_path, kept_lines)
    print("The patient record has been deleted successfully.")


def modify_patient_by_name(file_path):
    while True:
        word = input("Enter the patient's full name:").strip()
        if word == "":
            print("Please enter a full name.")
            again = input("Press Enter to try again, or Q to leave: ").strip().lower()
            if again == "q":
                return
            continue

        lines = rec_imp(file_path)
        records = group_patient_records(lines)
        matches = find_patient_records(records, word)
        count = len(matches)

        if count == 0:
            print("No patient found with that full name.")
            again = input("Press Enter to try again, or Q to leave: ").strip().lower()
            if again == "q":
                return
            continue

        break  # found something, so leave the loop

    if count > 1:
        print("Error: " + str(count) + " patients share that full name. Nothing was changed.")
        for record in matches:
            for line in record:
                print(line)
            print()
        return

    new_record = []
    for line in matches[0]:
        parts = line.split(": ", 1)
        label = parts[0]
        old_value = parts[1]
        new_value = input(label + " (" + old_value + "), press Enter to keep, or enter a new value: ").strip()
        if new_value == "":
            new_record.append(line)
        else:
            new_record.append(label + ": " + new_value)

    kept_lines = []
    for record in records:
        if record is matches[0]:
            for line in new_record:
                kept_lines.append(line)
        else:
            for line in record:
                kept_lines.append(line)
    rec_save(file_path, kept_lines)
    print("The patient record has been updated.")


def menu():
    print("1. Search")
    print("2. Modify Records")
    print("3. Delete Records")
    while True:
        choice = input("Please choose an option (1-3):").strip()
        if choice in ["1", "2", "3"]:
            break
        print("Invalid choice. Please select a valid option.")

    print("1. Patients")
    print("2. Doctors")
    print("3. Appointments")
    while True:
        type_choice = input("What record type?(1-3):").strip()
        if type_choice in ["1", "2", "3"]:
            break
        print("Invalid choice. Please select a valid record type.")
    if type_choice == "1":
        file_path = RECORDS["Patients"]
    elif type_choice == "2":
        file_path = RECORDS["Doctors"]
    elif type_choice == "3":
        file_path = RECORDS["Appointments"]
    if choice == "1" and type_choice == "1":
        search_patient_by_name(file_path)
        return
    if choice == "2" and type_choice == "1":
        modify_patient_by_name(file_path)
        return
    if choice == "3" and type_choice == "1":
        delete_patient_by_name(file_path)
        return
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
            
           

                