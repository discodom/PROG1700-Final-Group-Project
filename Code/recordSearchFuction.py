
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
    

        
   