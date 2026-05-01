# Create and Write to a File
from pathlib import Path

student_id = "2025-0928"
student_name = "lei"

documents_path = Path.home() / "Documents" / "Activity_5_Files"
documents_path.mkdir(parents=True, exist_ok=True)

file_path = documents_path / f"intro_{student_id}.txt"

file_path.write_text(f"Welcome {student_name} (ID: {student_id}) to File Handling in Python!")

print(f"File created and text written at: {file_path}")


# Read File Content
from pathlib import Path

student_id = "2025-0928"

documents_path = Path.home() / "Documents" / "Activity_5_Files"

file_path = documents_path / f"intro_{student_id}.txt"

content = file_path.read_text()

print(content)


# Append to a File
from pathlib import Path

student_id = "2025-0928"

file_path = Path.home() / "Documents" / "Activity_5_Files" / f"intro_{student_id}.txt"

with file_path.open("a") as f:
    f.write("\nThis is a new line.")

print(f"Line appended to: {file_path}")


# Write Multiple Lines
from pathlib import Path

student_id = "2025-0928"

documents_path = Path.home() / "Documents" / "Activity_5_Files"

file_path = documents_path / f"lines_{student_id}.txt"

lines = ["Line 1", "Line 2", "Line 3"]

with file_path.open("w") as f:
    f.write("\n".join(lines))

print(f"Multiple lines written to: {file_path}")


# Read File Line by Line
from pathlib import Path

student_id = "2025-0928"

file_path = Path.home() / "Documents" / "Activity_5_Files" / f"lines_{student_id}.txt"

with file_path.open("r") as f:
    for line in f:
        print(line.strip())


# Count Words in File
from pathlib import Path

student_id = "2025-0928"
student_name = "lei"

file_path = Path.home() / "Documents" / "Activity_5_Files" / f"lines_{student_id}.txt"

text = file_path.read_text()

word_count = len(text.split())

print(f"{student_name} (ID: {student_id}) - Word count in file '{file_path.name}': {word_count}")


# Cell 1: Create and Write to a File
from pathlib import Path

student_id = "2025-0928"
student_name = "lei"

documents_path = Path.home() / "Documents" / "Activity_5_Files"

documents_path.mkdir(parents=True, exist_ok=True)

file_path = documents_path / f"intro_{student_id}.txt"

file_path.write_text(f"Welcome {student_name} (ID: {student_id}) to File Handling in Python!")

print(f"File created and text written at: {file_path}")

# Cell 2: Copy File
import shutil
from pathlib import Path

student_id = "2025-0928"

documents_path = Path.home() / "Documents" / "Activity_5_Files"

# Define source and destination
src = documents_path / f"intro_{student_id}.txt"
dst = documents_path / f"intro_copy_{student_id}.txt"

# Copy file
shutil.copy(src, dst)

print(f"File copied successfully from {src.name} to {dst.name}.")


# Rename File
from pathlib import Path

student_id = "2025-0928"

documents_path = Path.home() / "Documents" / "Activity_5_Files"

old_file = documents_path / f"intro_copy_{student_id}.txt"
new_file = documents_path / f"intro_renamed_{student_id}.txt"

old_file.rename(new_file)

print(f"File renamed successfully from {old_file.name} to {new_file.name}.")


# Delete File
from pathlib import Path

student_id = "2025-0928"

documents_path = Path.home() / "Documents" / "Activity_5_Files"

file_path = documents_path / f"intro_renamed_{student_id}.txt"

if file_path.exists():
    file_path.unlink()
    print(f"File deleted successfully from: {file_path}")
else:
    print(f"No file found to delete at: {file_path}")


# Create Directory
from pathlib import Path

student_id = "2025-0928"

documents_path = Path.home() / "Documents" / "Activity_5_Files"

new_dir = documents_path / f"data_{student_id}"

new_dir.mkdir(parents=True, exist_ok=True)

print(f"Subdirectory created at: {new_dir}")


# Write JSON File
import json
from pathlib import Path

student_id = "2025-0928"

documents_path = Path.home() / "Documents" / "Activity_5_Files"

data_dir = documents_path / f"data_{student_id}"

data_dir.mkdir(parents=True, exist_ok=True)

data = {"name": "lei", "age": 21, "course": "Python Programming"}

file_path = data_dir / f"student_{student_id}.json"

with file_path.open("w") as f:
    json.dump(data, f, indent=4)

print(f"JSON file written at: {file_path}")


# Read JSON File
import json
from pathlib import Path

student_id = "2025-0928"

file_path = Path.home() / "Documents" / "Activity_5_Files" / f"data_{student_id}" / f"student_{student_id}.json"

with file_path.open("r") as f:
    data = json.load(f)

print(data)


# Write CSV File
import csv
from pathlib import Path

student_id = "2025-0928"
student_name = "lei"

documents_path = Path.home() / "Documents" / "Activity_5_Files"

file_path = documents_path / f"students_{student_id}.csv"

rows = [
    ["Name", "Student ID", "Score"],
    ["Anna", "2025-1001", 90],
    ["Ben", "2025-1002", 85],
    [student_name, student_id, 95]
]

with file_path.open("w", newline='') as f:
    writer = csv.writer(f)
    writer.writerows(rows)

print(f"CSV file created at: {file_path}")


# Read CSV File
import csv
from pathlib import Path

student_id = "2025-0928"

file_path = Path.home() / "Documents" / "Activity_5_Files" / f"students_{student_id}.csv"

with file_path.open("r") as f:
    reader = csv.reader(f)
    for row in reader:
        print(row)


# File Not Found Handling
from pathlib import Path

student_id = "2025-0928"

file_path = Path.home() / "Documents" / "Activity_5_Files" / f"missing_file_{student_id}.txt"

try:
    print(file_path.read_text())
except FileNotFoundError:
    print(f"File not found for Student ID: {student_id}")


# Count .txt Files
from pathlib import Path

student_id = "2025-0928"

documents_path = Path.home() / "Documents" / "Activity_5_Files"

txt_files = list(documents_path.glob("*.txt"))

print(f"Student ID: {student_id}")
print(f"Found {len(txt_files)} .txt files in {documents_path}")

for file in txt_files:
    print(file.name)


# File Metadata
import os
import time
from pathlib import Path

student_id = "2025-0928"

file_path = Path.home() / "Documents" / "Activity_5_Files" / f"intro_{student_id}.txt"

if file_path.exists():
    stat = file_path.stat()
    print(f"Student ID: {student_id}")
    print(f"File: {file_path.name}")
    print(f"Size: {stat.st_size} bytes")
    print(f"Last Modified: {time.ctime(stat.st_mtime)}")
else:
    print(f"File {file_path.name} not found for Student ID: {student_id}")


# Uppercase and Number Lines
from pathlib import Path

student_id = "2025-0928"

file_path = Path.home() / "Documents" / "Activity_5_Files" / f"lines_{student_id}.txt"

if not file_path.exists():
    sample_lines = ["Line 1", "Line 2", "Line 3"]
    file_path.write_text("\n".join(sample_lines))
    print(f"Sample file created for Student ID: {student_id}")

lines = file_path.read_text().splitlines()

with file_path.open("w") as f:
    for i, line in enumerate(lines, 1):
        f.write(f"{i}: {line.upper()}\n")

print(f"Lines formatted and updated in file: {file_path}")


# Reverse File Content
from pathlib import Path

student_id = "2025-0928"

file_path = Path.home() / "Documents" / "Activity_5_Files" / f"lines_{student_id}.txt"

if not file_path.exists():
    sample_lines = ["Line 1", "Line 2", "Line 3"]
    file_path.write_text("\n".join(sample_lines))
    print(f"Sample file created for Student ID: {student_id}")

lines = file_path.read_text().splitlines()

lines.reverse()

with file_path.open("w") as f:
    f.write("\n".join(lines))

print(f"File lines reversed for Student ID: {student_id}")


# Merge Two Files
from pathlib import Path

student_id = "2025-0928"

documents_path = Path.home() / "Documents" / "Activity_5_Files"

f1 = documents_path / f"intro_{student_id}.txt"
f2 = documents_path / f"lines_{student_id}.txt"

merged = documents_path / f"merged_{student_id}.txt"

if not f1.exists():
    f1.write_text(f"Welcome {student_id} to File Handling in Python!")
    print(f"Sample intro file created for Student ID: {student_id}")

if not f2.exists():
    f2.write_text("Line 1\nLine 2\nLine 3")
    print(f"Sample lines file created for Student ID: {student_id}")

with merged.open("w") as mf:
    mf.write(f1.read_text())
    mf.write("\n")
    mf.write(f2.read_text())

print(f"Files merged successfully for Student ID: {student_id}")