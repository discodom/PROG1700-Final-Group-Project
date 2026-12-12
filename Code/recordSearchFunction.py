#---------------------------------------
#Main Creator of File: Dominic Radley
#Final Project - PROG1700
#W0534133
#Last Updated: 2026-12-10
# Hours wasted: Around 5
#----------------------------------------

# Each file, and the text that starts each record in it.
# Appointments use "" which means every line is its own record.
RECORD_FILES = {
    "1": ["data/PatientMaster.txt", "Name: "],
    "2": ["data/DoctorDetails.csv", "Full Name: "],
    "3": ["data/AppointmentMaster.txt", ""],
}
#Sets a number to the choice
choices = {"1": "search", "2": "modify", "3": "delete"}

# reads every line that isnt empty from a file, and retuens them as a list. 
def read_lines(file_path):
    all_lines = []
    try:
        with open(file_path, "r") as file_handle:        
            for line in file_handle:
                line = line.strip()                      # strip() also removes  the new line at the end of each line
                if line != "":                           # skips empty lines
                    all_lines.append(line)
    except FileNotFoundError:
        print("File '" + file_path + "' not found.")
    return all_lines

#writes a list of lines to a file, replacing what was previously there 
def save_lines(file_path, all_lines):
    with open(file_path, "w") as file_handle:            # 'w' mode erases everything already in the file
        for line in all_lines:
            file_handle.write(line + "\n")               # adds a new line after writing

#Groups the lines into records. Each record is just a list of lines.
# a nre record starts on each line that begins with start_text
def make_records(all_lines, start_text):
    # A record is a list of lines. A new record starts on each line that begins with start_text.
    all_records = []
    for line in all_lines:
        if line.startswith(start_text):
            all_records.append([line])
        elif len(all_records) > 0:                       # skips lines that come before the first record
            all_records[-1].append(line) # affs the linne to the record above it 
    return all_records

# does the whole search modift or delete job for one record type
def run_record_action(action, file_path, start_text):
    #read file, group lines into record
    all_records = make_records(read_lines(file_path), start_text)
# asks for search query. Stops if nothing was enterd. 
    search_word = input("Search for a name: ").strip().lower()   # lower() ignores capitalization
    if search_word == "":
        print("Please type something to search for.")
        return

    # Find the records where the search word is in the first line
    matching_positions = []
    for record_position in range(len(all_records)):
        if search_word in all_records[record_position][0].lower():
            matching_positions.append(record_position)  # stores the position of the record, not the text

    if len(matching_positions) == 0:
        print("Could not find a matching record.")
        return
# shoes each matching file with a number, used for if more than 1 is found. 
    for shown_number in range(len(matching_positions)):
        print(str(shown_number + 1) + ".")
        for line in all_records[matching_positions[shown_number]]:
            print(line)
# if its a search, retuens after showing results.
    if action == "search":
        return
# if more than one match, ask what one to use. 
    chosen_number = 1
    if len(matching_positions) > 1:
        user_choice = input("Which number? (press Enter to cancel): ").strip()
        if not user_choice.isdigit() or int(user_choice) < 1 or int(user_choice) > len(matching_positions):   
            print("Nothing was changed.")
            return
        chosen_number = int(user_choice)                # starts at 1, but python starts counting at zero
    record_position = matching_positions[chosen_number - 1]
# appointments are one line so the user types the full line. 
    if action == "modify":
        if start_text == "":                            
            new_line = input("Type the full updated appointment, using commas: ").strip()
            if new_line != "":                          # Blank input keeps the old record unchanged
                all_records[record_position] = [new_line]
        else:
            new_record = []
            for line in all_records[record_position]:
                field_name = line.split(":")[0] # whats before colon (name, age, ect)
                field_value = line.split(": ")[1]# ehats after colon. 
                new_value = input(field_name + " (" + field_value + "), press Enter to keep, or type a new value: ").strip()
                if new_value == "": # if nothing typedm dont change
                    new_record.append(line)
                else:
                    new_record.append(field_name + ": " + new_value)
            all_records[record_position] = new_record
# make the user confirm, so they dont delete stuff stupidly.
    else:
        user_confirms = input("Permanently delete this record? (y/n): ").strip().lower()
        if user_confirms != "y":
            print("Nothing was changed.")
            return
        all_records.pop(record_position)                # pop() removes the record at that position

    lines_to_save = []
    for one_record in all_records:                      # Saves the whole list, not just the changed record
        for line in one_record:
            lines_to_save.append(line)
    save_lines(file_path, lines_to_save)
    print("Done.")

# asks user for what they want to dom then record type before running said action.
def menu():
    print("1. Search")
    print("2. Modify")
    print("3. Delete")
    action_choice = input("Choose 1-3: ").strip()

    print("1. Patients")
    print("2. Doctors")
    print("3. Appointments")
    record_type_choice = input("Choose 1-3: ").strip()
# stop if a choice isnt valid.
    if action_choice not in choices or record_type_choice not in RECORD_FILES:
        print("Invalid choice. Nothing was done.")
        return
    file_path, start_text = RECORD_FILES[record_type_choice]
    run_record_action(choices[action_choice], file_path, start_text)