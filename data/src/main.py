from student_operations import (
    add_student,
    delete_student,
    edit_student,
    grade_summary,
    load_students,
    search_student,
    view_students,
)


def main():
    students = load_students()

    while True:
        print("\n~~~~~~~ STUDENT PERFORMANCE TRACKER ~~~~~~~")
        print("1. View Student Records")
        print("2. Search Student Records")
        print("3. Add Student Records")
        print("4. Edit Student Records")
        print("5. Delete Student Records")
        print("6. View Grade Summary")
        print("7. Exit")
        print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")

        choice = input("Pick an option (1-7) (・ω・)ﾉ: ")

        if choice == "1":
            view_students(students)
        elif choice == "2":
            search_student(students)
        elif choice == "3":
            add_student(students)
        elif choice == "4":
            edit_student(students)
        elif choice == "5":
            delete_student(students)
        elif choice == "6":
            grade_summary(students)
        elif choice == "7":
            print("Exiting program. Bye-bye! (・ω・)ﾉｼ")
            break
        else:
            print("Invalid choice. Pick 1 to 7! (・_・;)")


if __name__ == "__main__":
    main()
