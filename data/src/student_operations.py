import json

FILE_PATH = "data/students.json"

subjects = [
    "Math2",
    "Math3",
    "Biology1",
    "Chem1",
    "Physics1",
    "Computer Science2",
    "PEHM2",
    "VE2",
    "Social Science2",
    "English2",
    "Filipino2",
]


# Helper: Load student records from JSON
def load_students():
    try:
        with open(FILE_PATH, "r") as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return []


# Helper: Save student records to JSON
def save_students(students):
    with open(FILE_PATH, "w") as file:
        json.dump(students, file, indent=4)


# 1. View all students
def view_students(students):
    print("\n~~~~~~~ ALL STUDENT RECORDS ~~~~~~~")
    if len(students) == 0:
        print("No students saved yet... (・_・;)")
    else:
        for s in students:
            print("ID:", s["id"])
            print("Name:", s["name"])
            print("Section:", s["section"])
            print("Grades:")
            for sub in subjects:
                print("  " + sub + ":", s["subjects"][sub])
            print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")


# 2. Search for a student by ID or Name
def search_student(students):
    print("\n~~~~~~~ SEARCH STUDENT ~~~~~~~")
    search = input("Enter Student ID or Name (・ω・)?: ").lower()
    found = False

    for s in students:
        if search in s["id"].lower() or search in s["name"].lower():
            found = True
            print("ID:", s["id"])
            print("Name:", s["name"])
            print("Section:", s["section"])
            print("Grades:")
            for sub in subjects:
                print("  " + sub + ":", s["subjects"][sub])
            print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")

    if not found:
        print("No student found... (>_<)")


# 3. Add a new student
def add_student(students):
    print("\n~~~~~~~ ADD STUDENT ~~~~~~~")
    new_id = input("Enter Student ID: ")

    for s in students:
        if s["id"].lower() == new_id.lower():
            print("That ID is already taken! (；￣Д￣)")
            return

    name = input("Enter Full Name: ")
    section = input("Enter Section: ")

    grades = {}
    for sub in subjects:
        while True:
            try:
                grade = float(input("Enter grade for " + sub + ": "))
                if 0 <= grade <= 100:
                    grades[sub] = grade
                    break
                else:
                    print("Please enter a grade between 0 and 100.")
            except ValueError:
                print("Invalid input. Enter a numeric grade.")

    student = {
        "id": new_id,
        "name": name,
        "section": section,
        "subjects": grades,
    }

    students.append(student)
    save_students(students)
    print("Student added and saved! ٩(◕‿◕｡)۶")


# 4. Edit an existing student
def edit_student(students):
    print("\n~~~~~~~ EDIT STUDENT ~~~~~~~")
    edit_id = input("Enter Student ID to edit: ")

    for s in students:
        if s["id"].lower() == edit_id.lower():
            print("Editing:", s["name"], "(・ω・)b")
            print("(Just press Enter to keep the old info)")

            new_name = input("New Name (" + s["name"] + "): ")
            if new_name != "":
                s["name"] = new_name

            new_section = input("New Section (" + s["section"] + "): ")
            if new_section != "":
                s["section"] = new_section

            ans = input("Do you want to change grades? (y/n): ").lower()
            if ans == "y":
                for sub in subjects:
                    old_grade = str(s["subjects"][sub])
                    new_grade = input(sub + " (" + old_grade + "): ")
                    if new_grade != "":
                        s["subjects"][sub] = float(new_grade)

            save_students(students)
            print("Student updated and saved! (ﾉ◕ヮ◕)ﾉ*:･ﾟ✧")
            return

    print("Student ID not found... (；一_一)")


# 5. Delete a student
def delete_student(students):
    print("\n~~~~~~~ DELETE STUDENT ~~~~~~~")
    del_id = input("Enter Student ID to delete: ")

    for i in range(len(students)):
        if students[i]["id"].lower() == del_id.lower():
            confirm = input(
                "Are you sure you want to delete "
                + students[i]["name"]
                + "? (y/n) (・_・;): "
            ).lower()
            if confirm == "y":
                students.pop(i)
                save_students(students)
                print("Student deleted! (￣^￣)ゞ")
            else:
                print("Cancelled! (´･ω･`)")
            return

    print("Student ID not found... (；一_一)")


# 6. View average grade summary
def grade_summary(students):
    print("\n~~~~~~~ GRADE SUMMARY ~~~~~~~")
    search = input("Enter ID or Name (or press Enter for everyone): ").lower()
    found = False

    for s in students:
        if (
            search == ""
            or search in s["id"].lower()
            or search in s["name"].lower()
        ):
            found = True
            total = 0
            for sub in subjects:
                total += s["subjects"][sub]

            avg = total / len(subjects)
            print(
                s["id"],
                "-",
                s["name"],
                "(" + s["section"] + ") | Average:",
                round(avg, 2),
                "✨",
            )

    if not found:
        print("No student found... (>_<)")
