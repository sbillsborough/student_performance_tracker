# Console-based Student Performance Tracker

# Module List
modules = [
    "Programming",
    "Networking",
    "Database Systems",
    "Academic and Professional Skills",
]

# Student Class
class Student:
    def __init__(self, name, module_list, marks_list):
        self.name = name
        self.module_list = module_list
        self.marks_list = marks_list
        self.average = self.calculate_average()
        self.grade = self.determine_grade()

    def calculate_average(self):
        if len(self.marks_list) == 0:
            return 0.0

        total = 0.0
        for mark in self.marks_list:
            total += mark

        return round(total / len(self.marks_list), 2)

    def determine_grade(self):
        if self.average >= 70.0:
            return "Distinction"
        elif self.average >= 60.0:
            return "Merit"
        elif self.average >= 50.0:
            return "Pass"
        else:
            return "Fail"

    def display_summary(self):
        print("\n--- Performance Summary ---")
        print(f"Student Name : {self.name}")
        print(f"Average Score: {self.average:.2f}%")
        print(f"Final Grade  : {self.grade}")
        print("Module Breakdown:")

        # Loop through indices to match each module with its corresponding mark
        for i in range(len(self.module_list)):
            print(f"  - {self.module_list[i]}: {self.marks_list[i]:.2f}%")

# PerformanceTracker class for student records, input validation, and console menu

class PerformanceTracker:
    def __init__(self, module_list):
        self.module_list = module_list
        self.students = []

    # Prompt user until a non-empty name is entered and removes whitespace from the beginning and end of the string. If the name is empty, it prints an error message and prompts again.
    def valid_name(self):
        while True:
            name = input("Enter student name: ").strip()
            if name:
                return name
            else:
                print("Name cannot be empty. Please try again.")
    
    # Prompt user until a valid mark is entered for the specified module. It checks if the input is a number between 0 and 100. If the input is invalid, it prints an error message and prompts again.
    def valid_mark(self, module_name):
        while True:
            try:
                mark = float(input(f"Enter mark for {module_name}: "))
                if 0 <= mark <= 100:
                    return mark
                else:
                    print("Invalid mark. Please enter a number between 0 and 100.")
            except ValueError:
                print("Invalid input. Please enter a valid number.")

    # add_student method to add a new student record. It prompts for the student's name and marks for each module, creates a Student object, and adds it to the students list.
    def add_student(self):
        print("Add a new student:")
        name = self.valid_name()
        marks = []

        # Iterate through the modules list to collect each mark
        for module in self.module_list:
            mark = self.valid_mark(module)
            marks.append(mark)

        student = Student(name, self.module_list, marks)
        self.students.append(student)
        print(f"Student {name} added successfully.")

    # display_all_students method to display a summary of all students' performance. It iterates through the students list and calls the display_summary method for each student.
    def display_all_students(self):
        print("All Student Records:")
        if len(self.students) == 0:
            print("No student records available.")
        else:
            for student in self.students:
                student.display_summary()

        count = len(self.students)
        for student in self.students:
            print(f"Total Students: {count} | Average: {student.average:.2f}% | Grade: {student.grade}")
            for i in range(len(student.module_list)):
                print(f"    {student.module_list[i]}: {student.marks_list[i]:.2f}%")
            count += 1

    # run_menu method to display the console menu and handle user input. It provides options to add a student, view all students, or exit the program. The method runs in an indefinite loop until the user chooses to exit.
    def run_menu(self):
            """Run an indefinite while loop for the console menu until Exit is chosen."""
            while True:
                print("Student Performance Tracker Menu:")
                print("1. Add Student Record")
                print("2. View All Student Records")
                print("3. Exit")
    
                try:
                    choice = int(input("Select an option (1-3): ").strip())
                except ValueError:
                    print("Error: Please enter a valid number (1, 2, or 3).")
                    continue
    
                if choice == 1:
                    self.add_student()
                elif choice == 2:
                    self.display_all_students()
                elif choice == 3:
                    print(f"Exiting program. Total students recorded: {len(self.students)}.")
                    break
                else:
                    print("Error: Invalid choice. Please select 1, 2, or 3.")


# Start the application
if __name__ == "__main__":
    tracker = PerformanceTracker(modules)
    tracker.run_menu()