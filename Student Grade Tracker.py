def grade_tracker():
    grades = {}

    while True:
        print("\n=== Student Grade Tracker ===")
        print("1. Add/Edit Student Grade")
        print("2. View All Grades")
        print("3. Calculate Average Grade")
        print("4. Exit")

        choice = input("Choose an option (1-4): ")

        # Add or update student grade
        if choice == "1":
            name = input("Enter student name: ")
            grade = float(input("Enter student grade (0-100): "))
            grades[name] = grade
            print(f"Grade saved for {name}.")

        # View all grades
        elif choice == "2":
            if not grades:
                print("No grades recorded yet.")
            else:
                print("\n--- Student Grades ---")
                for student, grade in grades.items():
                    print(f"{student}: {grade}")

        # Average grade
        elif choice == "3":
            if not grades:
                print("No grades available to calculate average.")
            else:
                avg = sum(grades.values()) / len(grades)
                print(f"Class Average: {avg:.2f}")

        # Exit
        elif choice == "4":
            print("Exiting Grade Tracker. Goodbye!")
            break

        else:
            print("Invalid option. Please enter 1–4.")

# Run the program
grade_tracker()
