
#CHANGE PLACEHOLDERS BEFORE IMPLEMENTATION!!!!
RECORDS = {
    "Patients": "PatientMaster.txt",
    "Doctors":"/DoctorDetails.csv",
    "Appointments":"/AppointmentMaster.csv",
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
            match_record.append(records[i])
    return match_record

def record_choose():