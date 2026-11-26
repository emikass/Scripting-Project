import csv
import hashlib
from pathlib import Path
from datetime import datetime


# Load known hashes from the reference CSV file
def load_hashes(csv_file):
    hashes = []

    try:
        with open(csv_file, "r", newline="", encoding="utf-8") as file:
            reader = csv.reader(file)
            header = next(reader)
            hash_column = header.index("sha256")

            for row in reader:
                if len(row) > hash_column:
                    hashes.append(row[hash_column].strip().lower())

    except FileNotFoundError:
        print("Reference CSV file was not found.")
    except (ValueError, OSError, StopIteration):
        print("Could not read the reference CSV file.")

    return hashes


# Calculate the SHA-256 hash of a file
def calculate_hash(file_path):
    sha = hashlib.sha256()

    with open(file_path, "rb") as file:
        data = file.read()
        sha.update(data)

    return sha.hexdigest()


# Scan the folder and collect file information
def scan_folder(folder, known_hashes):
    results = []
    folder = Path(folder)

    for file_path in folder.rglob("*"):
        if file_path.is_file():
            try:
                file_hash = calculate_hash(file_path)
                file_info = file_path.stat()

                if file_hash in known_hashes:
                    status = "KNOWN"
                else:
                    status = "UNKNOWN"

                record = {
                    "filename": str(file_path.relative_to(folder)),
                    "extension": file_path.suffix,
                    "size": file_info.st_size,
                    "modified": datetime.fromtimestamp(
                        file_info.st_mtime
                    ).strftime("%Y-%m-%d %H:%M:%S"),
                    "sha256": file_hash,
                    "status": status
                }

                results.append(record)

            except OSError:
                print("Could not read file:", file_path)

    return results


# Find files with matching hashes
def find_duplicates(results):
    groups = {}

    for record in results:
        file_hash = record["sha256"]

        if file_hash not in groups:
            groups[file_hash] = []

        groups[file_hash].append(record["filename"])

    duplicates = {}

    for file_hash in groups:
        if len(groups[file_hash]) > 1:
            duplicates[file_hash] = groups[file_hash]

    return duplicates


# Save the scan results to a text report
def save_report(results, duplicates):
    output_folder = Path("reports")
    output_folder.mkdir(exist_ok=True)

    report_file = output_folder / "triage_report.txt"

    with open(report_file, "w", encoding="utf-8") as file:
        file.write("FILE TRIAGE REPORT\n\n")
        file.write("Files scanned: " + str(len(results)) + "\n")

        known = 0
        unknown = 0

        for record in results:
            if record["status"] == "KNOWN":
                known += 1
            else:
                unknown += 1

        file.write("Known: " + str(known) + "\n")
        file.write("Unknown: " + str(unknown) + "\n\n")

        for record in results:
            file.write("File: " + record["filename"] + "\n")
            file.write("Extension: " + record["extension"] + "\n")
            file.write("Size: " + str(record["size"]) + " bytes\n")
            file.write("Modified: " + record["modified"] + "\n")
            file.write("SHA256: " + record["sha256"] + "\n")
            file.write("Status: " + record["status"] + "\n\n")

        file.write("DUPLICATES\n")

        if duplicates:
            for file_hash in duplicates:
                file.write(file_hash + "\n")

                for name in duplicates[file_hash]:
                    file.write(" - " + name + "\n")
        else:
            file.write("No duplicates found.\n")

        file.write("\nUNKNOWN means the hash was not found in the reference list.\n")
        file.write("It does not automatically mean a file is malicious or safe.\n")

    print("Report saved to", report_file)


# TEST 1 - LOAD HASHES

project_folder = Path("C:/Users/emili/Documents/Year2ScriptingProject/COMP_H2702_File_Triage_Student_Package")

known_hashes = load_hashes(project_folder / "hashes_reference.csv")

print("TEST 1")
print("Known hashes loaded:", len(known_hashes))
print(known_hashes)

# TEST 2 - CALCULATE HASH

project_folder = Path("C:/Users/emili/Documents/Year2ScriptingProject/COMP_H2702_File_Triage_Student_Package")

files = list(project_folder.rglob("*"))

sample_file = None

for file_path in files:
    if file_path.is_file() and file_path.name != "hashes_reference.csv":
        sample_file = file_path
        break

if sample_file is not None:
    file_hash = calculate_hash(sample_file)

    print("TEST 2")
    print("File tested:", sample_file.name)
    print("SHA256:", file_hash)
else:
    print("No file was found to test.")

    # TEST 3 - SCAN FOLDER

project_folder = Path("C:/Users/emili/Documents/Year2ScriptingProject/COMP_H2702_File_Triage_Student_Package")

known_hashes = load_hashes(project_folder / "hashes_reference.csv")

results = scan_folder(project_folder, known_hashes)

print("TEST 3 - FOLDER SCAN")

for record in results:
    print(record)

print("Total files scanned:", len(results))

# TEST 4 - FIND DUPLICATES

project_folder = Path("C:/Users/emili/Documents/Year2ScriptingProject/COMP_H2702_File_Triage_Student_Package")

known_hashes = load_hashes(project_folder / "hashes_reference.csv")

results = scan_folder(project_folder, known_hashes)

duplicates = find_duplicates(results)

print("TEST 4 - DUPLICATE DETECTION")
print("Duplicate groups:", len(duplicates))

for file_hash in duplicates:
    print("Hash:", file_hash)
    print("Files:", duplicates[file_hash])

    # TEST 5 - SAVE REPORT

project_folder = Path("C:/Users/emili/Documents/Year2ScriptingProject/COMP_H2702_File_Triage_Student_Package")

known_hashes = load_hashes(project_folder / "hashes_reference.csv")

results = scan_folder(project_folder, known_hashes)

duplicates = find_duplicates(results)

save_report(results, duplicates)
