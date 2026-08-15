import csv

students = []

# Read the original CSV file
with open("Beginner/FileHandling/student_marks.csv", "r") as file:

    reader = csv.DictReader(file)

    for row in reader:

        # Rename blank first column to Name
        row["Name"] = row.pop("")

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

        for subject in subjects:

            marks = row[subject].strip()

            if marks == "":
                marks = "0"
                row[subject] = "0"

            total += int(marks)

        average = total / len(subjects)

        row["total_marks"] = total
        row["Average"] = round(average, 2)

        students.append(row)

# Create a new CSV file
with open("Beginner/FileHandling/student_result.csv", "w", newline="") as file:

    fieldnames = [
        "Name",
        "Gender",
        "DOB",
        "Maths",
        "Physics",
        "Chemistry",
        "English",
        "Biology",
        "Economics",
        "History",
        "total_marks",
        "Average"
    ]

    writer = csv.DictWriter(file, fieldnames=fieldnames)

    writer.writeheader()

    for student in students:
        writer.writerow(student)

print("student_result.csv created successfully.")