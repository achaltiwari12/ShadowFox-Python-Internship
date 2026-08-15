import csv

students = []

# Open CSV file in read mode
with open("Beginner/FileHandling/student_marks.csv", "r") as file:

    reader = csv.DictReader(file)

    for row in reader:

        # Rename blank first column to Name
        row["Name"] = row.pop("")

        # Subject list
        subjects = [
            "Maths",
            "Physics",
            "Chemistry",
            "English",
            "Biology",
            "Economics",
            "History"
        ]

        total = 0

        # Calculate total marks
        for subject in subjects:
            marks = row[subject].strip()

            if marks == "":
                marks = "0"

            total += int(marks)

        average = total / len(subjects)

        # Add new fields
        row["total_marks"] = total
        row["Average"] = round(average, 2)

        students.append(row)

# Print dictionary
print("Student Dictionary:\n")

for student in students:
    print(student)

# Create a new text file and write updated information
with open("Beginner/FileHandling/student_details.txt", "w") as file:

    for student in students:

        file.write(f"Name : {student['Name']}\n")
        file.write(f"Gender : {student['Gender']}\n")
        file.write(f"DOB : {student['DOB']}\n")
        file.write(f"Maths : {student['Maths']}\n")
        file.write(f"Physics : {student['Physics']}\n")
        file.write(f"Chemistry : {student['Chemistry']}\n")
        file.write(f"English : {student['English']}\n")
        file.write(f"Biology : {student['Biology']}\n")
        file.write(f"Economics : {student['Economics']}\n")
        file.write(f"History : {student['History']}\n")
        file.write(f"Total Marks : {student['total_marks']}\n")
        file.write(f"Average : {student['Average']}\n")
        file.write("-" * 40 + "\n")

print("\nstudent_details.txt created successfully.")