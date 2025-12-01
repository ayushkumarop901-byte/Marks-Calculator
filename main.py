class Student:
    def __init__(self, name):
        self.name = name
        self.subjects = {}

    def add_marks(self, subject, marks):
        """Add marks for a subject."""
        if 0 <= marks <= 100:
            self.subjects[subject] = marks
        else:
            print("Marks must be between 0 and 100.")

    def calculate_total(self):
        """Calculate total marks."""
        return sum(self.subjects.values())

    def calculate_percentage(self):
        """Calculate percentage."""
        if len(self.subjects) == 0:
            return 0
        return self.calculate_total() / len(self.subjects)

    def display_report(self):
        """Display student mark sheet."""
        print("\n===== Marksheet =====")
        print(f"Student Name: {self.name}")
        print("----------------------")

        for subject, marks in self.subjects.items():
            print(f"{subject}: {marks}")

        total = self.calculate_total()
        percentage = self.calculate_percentage()

        print("----------------------")
        print(f"Total Marks: {total}")
        print(f"Percentage: {percentage:.2f}%")
        print("======================\n")


# Main program
def main():
    name = input("Enter student name: ")
    student = Student(name)

    num_subjects = int(input("How many subjects? "))

    for _ in range(num_subjects):
        subject = input("Enter subject name: ")
        marks = float(input(f"Enter marks for {subject}: "))
        student.add_marks(subject, marks)

    student.display_report()


if __name__ == "__main__":
    main()
