def find_patients_by_disease(patients_list, disease):
    found_patients = []
    for patient in patients_list:
        if patient.get("Disease") == disease:
            found_patients.append(patient.get("Name"))
    return found_patients

if __name__ == "__main__":
    patients = [
        {"Name": "Alice", "Age": 30, "Disease": "Flu"},
        {"Name": "Bob", "Age": 45, "Disease": "Diabetes"},
        {"Name": "Charlie", "Age": 35, "Disease": "Flu"}
    ]
    
    search_disease = "Flu"

    patients_with_disease = find_patients_by_disease(patients, search_disease)

    print(f"Patients with {search_disease}: {patients_with_disease}")

