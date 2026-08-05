class Student:
    def __init__(self,student_id, name):
        self.id = student_id
        self.name = name
        self.enrolled_in = []

class Teacher:
    def __init__(self,teacher_id, name, speciality):
        self.id = teacher_id
        self.name = name
        self.speciality = speciality

student_db = []
teacher_db = []
next_student_id = 1
next_teacher_id = 1

def add_teacher(name,speciality):
    global next_teacher_id
    new_teacher = Teacher(next_teacher_id, name, speciality)
    teacher_db.append(new_teacher)
    next_teacher_id += 1
    print(f"Core: Teacher '{name}' added successfully")
def add_student(name):
    global next_student_id

    new_student = Student(next_student_id, name)
    student_db.append(new_student)
    next_student_id += 1

    print(f"Core: Student '{name}' added successfully")
def list_students():
    print("\n---Student List")
    if len(student_db) == 0:
        print("no student in the system")

    else:
        for student in student_db:
            print(f"ID:{student.id}, NAME:{student.name}, Enrolled in: {student.enrolled_in}")

def list_teachers():
    print("\n---Teacher List")
    if len(teacher_db) == 0:
        print("no teacher in the system")

    else:
        for teacher in teacher_db:
            print(f"ID:{teacher.id}, NAME:{teacher.name}, Speciality: {teacher.speciality}")

def find_students(term):
    term = term.lower()

    print(f"\n--- Finding Students matching '{term}' ---")
    result = []

    for student in student_db:
        if term in student.name.lower() or str(student.id) == term or any(term in subject.lower() for subject in student.enrolled_in):
            result.append(student)

    if len(result) == 0:
        print("No match found")
    else:
        for student in result:
            print(f"ID:{student.id}, NAME:{student.name}, Enrolled in:{student.enrolled_in}")

def find_teachers(term):
    print(f"\n--- Finding Teachers matching '{term}' ---")
    result = []
    term = term.lower()

    for teacher in teacher_db:
        if term in teacher.name.lower() or term in teacher.speciality.lower() or str(teacher.id) == term :
            result.append(teacher)
    if len(result) == 0:
        print("No match found")
    else:
        for teacher in result:
            print(f"ID:{teacher.id}, NAME:{teacher.name}, Speciality: {teacher.speciality}")
def find_student_by_id(student_id):
    for student in student_db:
        if student.id == student_id:
            return student
    return None
def front_desk_register(name, instrument):
    global next_student_id


    new_student = Student(next_student_id, name)
    student_db.append(new_student)
    next_student_id += 1
   
    # TODO: Immediately call front_desk_enrol() using the new student's ID and the provided instrument.
    front_desk_enrol(new_student.id, instrument)
    print(f"Front Desk: Successfully registered '{name}' and enrolled them in '{instrument}'.")

def front_desk_enrol(student_id, instrument):
    student = find_student_by_id(student_id)
    if student:
        student.enrolled_in.append(instrument)
        print(f"Front Desk: Enrolled student {student_id} in '{instrument}'.")
    else:
        print(f"Error: Student ID {student_id} not found.")


def front_desk_lookup(term):
    print(f"\n--- Performing lookup for '{term}' ---")
    find_students(term)
    find_teachers(term)

def main():
    """Runs the main interactive menu for the receptionist."""

    add_teacher("Dr. Keys", "Piano")
    add_teacher("Ms. Fret", "Guitar")

    while True:
        print("\n===== Music School Front Desk =====")
        print("1. Register New Student")
        print("2. Enrol Existing Student")
        print("3. Lookup Student or Teacher")
        print("4. (Admin) List all Students")
        print("5. (Admin) List all Teachers")
        print("q. Quit")
        
        choice = input("Please enter your choice: ")

        if choice == '1':
            name = input("Please enter student name: ")
            instrument = input("Please enter instrument to enrol in: ")
            front_desk_register(name, instrument)
            print("Do you want to continue or quit?")
            print("1. Continue")
            print("q. Quit")
            choice = input("Please enter your choice: ")
            if choice.lower() == 'q':
                print("thank you for using MSMS, GOODBYE!")
                break
        elif choice == '2':
            try:
                student_id = int(input("Please enter student ID: "))
                instrument = input("Please enter instrument to enrol in: ")
                front_desk_enrol(student_id, instrument)
            except ValueError:
                print("Invalid ID. Please Please enter a number.")
            print("Do you want to continue or quit?")
            print("1. Continue")
            print("q. Quit")
            choice = input("Please enter your choice: ")
            if choice.lower() == 'q':
                print("thank you for using MSMS, GOODBYE!")
                break
        elif choice == '3':
            term = input("Please enter search term: ")
            front_desk_lookup(term)
            print("Do you want to continue or quit?")
            print("1. Continue")
            print("q. Quit")
            choice = input("Please enter your choice: ")
            if choice.lower() == 'q':
                print("thank you for using MSMS, GOODBYE!")
                break
        elif choice == '4':
            list_students()
            print("Do you want to continue or quit?")
            print("1. Continue")
            print("q. Quit")
            choice = input("Please enter your choice: ")
            if choice.lower() == 'q':
                print("thank you for using MSMS, GOODBYE!")
                break
        elif choice == '5':
            list_teachers()
            print("Do you want to continue or quit?")
            print("1. Continue")
            print("q. Quit")
            choice = input("Please enter your choice: ")
            if choice.lower() == 'q':
                print("thank you for using MSMS, GOODBYE!")
                break
        elif choice.lower() == 'q':
            print("thank you for using MSMS, GOODBYE!")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()