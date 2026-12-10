#---------------------------------------
#Main Creator of File: Dominic Radley
#Final Project - PROG1700
#W0534133
#Last Updated: 2026-12-10
# Hours wasted: Around 5
#----------------------------------------
'''
Records is the files this code will read from to function.
This is a constant value because it should never need to be changed.
'''
RECORDS = {
    "Patients": "data/PatientMaster.txt",
    "Doctors":"data/DoctorDetails.csv",
    "Appointments":"data/AppointmentMaster.txt",
}
def rec_imp(file_path):
    try:
        with open(file_path, 'r') as file:           # using with closes the file once this block of code is finished. 
            records = []
            for line in file:
                line = line.strip()                  # strip() also removes the new line at the end of each line
                if line:                             # This skips empty strings.
                    records.append(line)
            return records
    except FileNotFoundError:
        print(f"File '{file_path}' not found.")
        return []

def rec_ser(records):
    word = input("Search for:").strip().lower()      # lower() ignores capitalization, quality of life improvement for anyone actually using this. 
    if not word:
        print("Please enter a search term.")
        return []

    match_record = []
    for i in range(len(records)):
        if word in records[i].lower():               # checks if word actually is anywhwres in the file
            match_record.append(i)                   # Stores the position of where it matches, instead of storing the text 
            print(records[i])
    if len(match_record) == 0:
        print("Could not find a matching record.")
    return match_record

def record_choose(records):
    while True:
        matches = rec_ser(records)                   # Returns a list of positions instead of the record.
        if len(matches) == 0:
            again = input("Search again? (y/n):").strip().lower()
            if again != "y":
                return None                          # None means that the user has quit the program.
            continue

        while True:
            choice = input("What record? (number, or press Enter to search again):").strip()
            if choice == "":
                break                                # Leaves the loop, and retuens to the search funtion.
            if not choice.isdigit():                 # isdigit() checks that the input is only digits, so no incorrect data can be entered/ 
                print("Invalid input. Please enter a number.")
                continue
            number = int(choice)
            if number < 1 or number > len(matches):
                print("Invalid choice. Please select a valid record number.")
                continue
            return matches[number - 1]               # starts at 1, but python starts counting at zero, so removes 1 to make it work.

def rec_mod(records, location):
    newln = input("Enter the record, with updated information. Don't forget to use commas.:").strip()
    if newln != "":                                  # Blank input keeps the old record unchanged, checks if newline isnt equal to anything ()
        records[location] = newln                    # Replaces the item at that position in the list

def rec_del(records, location):
    conf=input("---Are you sure you want to permanently delete this record? (y/n):---").strip().lower()
    if conf == "y":
        records.pop(location)                        # pop() removes the item at that position from the list
        print("---The record has been deleted successfully.---")
    else:
        print("---Nothing has been changed.---")

def rec_save(file_path, records):
    file = open(file_path, 'w')                      # 'w' mode erases everything already in the file, (write)
    for line in records:
        file.write(line + '\n')                      # adds a new line after writing. 
    file.close()

def group_patient_records(lines):
    records = []
    for line in lines:
        if line.startswith("Name: "):                # checks if the line starts with Name: 
            records.append([line])                   # starts new list for the paient, with Name as the first item.
        elif len(records) > 0:                       # only runs if it didnt start with name: stops an indexerror by skipping if doesnt exist. 
            records[-1].append(line)                 
    return records


def find_patient_records(records, full_name):
    wanted = " ".join(full_name.split()).lower()     # removes extra spaces between words and makes everything lowercase. Wanted is the users input cleaned, of th search paramter
    matches = []                                     # Makes empty list.
    for record in records:
        name_line = record[0]
        name = name_line[6:]                         # specifies to skip 6 characters. this is done because we want to skip Name: and the space after 
        name = " ".join(name.split()).lower()        # Same cleanup as above, so spacing and case don't matter
        if name == wanted:
            matches.append(record)
    return matches


def search_patient_by_name(file_path):
    while True:
        word = input("Enter the patient's full name:").strip()
        if word == "":
            print("Please enter a full name.")
            again = input("Press Enter to try again, or Q to leave: ").strip().lower()
            if again == "q":                         # Q exits the program
                return                               
            continue                                 

        lines = rec_imp(file_path)  #reads patient file, and returns data
        records = group_patient_records(lines) # groups the data from before into one list for every patient. 
        matches = find_patient_records(records, word)  #searches for patient by using user inputted data (word)
        count = len(matches) # counts the amt of matching records. 

        if count == 0: # nothing matched user unput 
            print("No patient found with that full name.")
            again = input("Press Enter to try again, or Q to leave: ").strip().lower() 
            if again == "q": #quits
                return
            continue

        if count == 1: # if found only one match, shows the patient data
            for line in matches[0]:
                print(line)
        else:
            print("Error: " + str(count) + " patients share that full name.") # shows that there might be 2 patint fiels for one person (if happens should probably check to see if 2 people have same name or not.)
            for record in matches: # also prints both records.
                for line in record:
                    print(line)
                print()                              # print() with nothing inside prints a blank line
        return


def delete_patient_by_name(file_path):
    while True:
        word = input("Enter the patient's full name:").strip() #asks user to input the name 
        if word == "":
            print("Please enter a full name.")
            again = input("Press Enter to try again, or Q to leave: ").strip().lower()
            if again == "q": #enter to quit program
                return
            continue

        lines = rec_imp(file_path) # reads patient file
        records = group_patient_records(lines) # split into one group per patient
        matches = find_patient_records(records, word) # finds patient by the typed name 
        count = len(matches) # counts the amnt of patients that matched the search query 

        if count == 0: # if nothing matches user search query
            print("No patient found with that full name.")
            again = input("Press Enter to try again, or Q to leave: ").strip().lower()
            if again == "q":
                return
            continue

        break                                        # Found at least one match, so stop the loop here

    if count > 1: # if more than one patient shares that name
        print("Error: " + str(count) + " patients share that full name. Nothing was deleted.")
        for record in matches:
            for line in record:
                print(line)
            print()
        return

    for line in matches[0]: #shows patient full record 
        print(line)
    confirm = input("Are you sure you want to permanently delete this patient? (y/n):").strip().lower() #checks with user if they actually want to (asks )
    if confirm != "y": # if the user doesnt answer yes then do not delete anthing, show message saying thay
        print("Nothing has been changed.")
        return
#so overbuilt that german automakers would hire me on the spot if they saw this 

    kept_lines = [] #starting a empty list
    for record in records: #every patient file. 
        if record is not matches[0]: #skips the pateitnt that has been queued for deletion.                 
            for line in record: # copys all other patients who are not queued for deletion into kept lines. 
                kept_lines.append(line)
    rec_save(file_path, kept_lines) #overwites patient file with the kept lines.
    print("The patient record has been deleted successfully.")


def modify_patient_by_name(file_path):
    while True: #repeats until a name is given, or user quits with q
        word = input("Enter the patient's full name:").strip()
        if word == "":
            print("Please enter a full name.")  # makes sure that the input isnt blank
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

        break                                        # Found at least one match, so stop the loop here

    if count > 1:
        print("Error: " + str(count) + " patients share that full name. Nothing was changed.")
        for record in matches:
            for line in record:  
                print(line)
            print()
        return

    new_record = []
    for line in matches[0]:                          # Handles each line of the record
        parts = line.split(": ", 1)                  
        label = parts[0]                             
        old_value = parts[1]                         
        new_value = input(label + " (" + old_value + "), press Enter to keep, or enter a new value: ").strip()
        if new_value == "":
            new_record.append(line)                  
        else:
            new_record.append(label + ": " + new_value)

    kept_lines = [] #empty list for everything kept
    for record in records:
        if record is matches[0]:                    # finds patient being edited the "is" checks that its the same object instead of a matching name.   
            for line in new_record:
                kept_lines.append(line)
        else: # keeps all other peoples files unchanged 
            for line in record:
                kept_lines.append(line)
    rec_save(file_path, kept_lines) #writes the lines
    print("The patient record has been updated.")

#only not overbuilt thing so far!!!!!!!!!!!!!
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
    if choice == "1" and type_choice == "1":         # Patients + search uses the name-based search instead of the generic one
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
    if position is None:                             # None means the user backed out, so nothing is changed or saved
        return

    if choice == "2":
        rec_mod(records, position)
    else:                                            
        rec_del(records, position)
    rec_save(file_path, records)                     # Saves the whole list, not just the changed item
