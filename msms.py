class Student:
    #create a Student object with ID, name and an empty enrolled course lise
    def __init__(self,student_id, name):
        self.id = student_id    #Store the student's unique Id
        self.name = name        #Store the student's name
        self.enrolled_in = []   #Store the instruments the student is enrolled in

class Teacher:
    #Create a Teacher object with ID, name and speciality
    def __init__(self,teacher_id, name, speciality):
        self.id = teacher_id            #Store the teacher's unique id
        self.name = name                #Store the teacher's name
        self.speciality = speciality    #Store the teacher's speciality
#List used as an in-memory database
student_db = []     #Store all Students objects
teacher_db = []     #Store all Teachers objects
#Auto-increment IDs for new records
next_student_id = 1 
next_teacher_id = 1

def add_teacher(name,speciality):
    #use the global ID counter
    global next_teacher_id

    #Create a new teacher object
    new_teacher = Teacher(next_teacher_id, name, speciality)

    #Save the teacher into the database
    teacher_db.append(new_teacher)

    #prepare for the next available ID
    next_teacher_id += 1

    print(f"Core: Teacher '{name}' added successfully")

def add_student(name):
    #use the gloabl ID counter
    global next_student_id

    #Create a new student object
    new_student = Student(next_student_id, name)

    #Save the teacher into the database
    student_db.append(new_student)

    #prepare for the next available ID
    next_student_id += 1

    print(f"Core: Student '{name}' added successfully")

def list_students():
    #Display all students currently
    print("\n---Student List")
    if len(student_db) == 0:
        print("no student in the system")

    else:
        for student in student_db:
            print(f"ID:{student.id}, NAME:{student.name}, Enrolled in: {student.enrolled_in}")

def list_teachers():
    #Display all teachers currently
    print("\n---Teacher List")
    if len(teacher_db) == 0:
        print("no teacher in the system")

    else:
        for teacher in teacher_db:
            print(f"ID:{teacher.id}, NAME:{teacher.name}, Speciality: {teacher.speciality}")

def find_students(term):
    #Convert the search term to lowercase for case-insensitive searching
    term = term.lower()

    print(f"\n--- Finding Students matching '{term}' ---")
    result = []

    for student in student_db:
        #Search by student's name, student's ID or enrolled instrument
        if term in student.name.lower() or str(student.id) == term or any(term in subject.lower() for subject in student.enrolled_in):
            #Add the student to the result list if any search condition matches
            result.append(student)

    if len(result) == 0:
        #Show none if there is no student match
        print("No match found")
    else:
        for student in result:
            #Show the ID, the name and the enrolled instrument of the matching student
            print(f"ID:{student.id}, NAME:{student.name}, Enrolled in:{student.enrolled_in}")

def find_teachers(term):
    print(f"\n--- Finding Teachers matching '{term}' ---")
    result = []
    #Convert the search term to lowercase for case-insensitive searching
    term = term.lower()

    for teacher in teacher_db:
        #Search by teacher's name, teacher's ID or teacher's speciality
        if term in teacher.name.lower() or term in teacher.speciality.lower() or str(teacher.id) == term :
            #Add the teacher to the result list if any search condition matches
            result.append(teacher)
    if len(result) == 0:
            #Show none if there is no student match 
        print("No match found")
    else:
        for teacher in result:
            #Show the ID, the name and the speciality of the matching teacher
            print(f"ID:{teacher.id}, NAME:{teacher.name}, Speciality: {teacher.speciality}")
#Just for the enrollment
def find_student_by_id(student_id):
    for student in student_db:
        #Find a student by it's ID
        if student.id == student_id:
            #Return the student that match the ID
            return student
    #Return none if nothing found
    return None

def front_desk_register(name, instrument):
    #use the global ID counter
    global next_student_id

    #store a new data in student
    new_student = Student(next_student_id, name)
    student_db.append(new_student)
    #prepared for the next available ID
    next_student_id += 1
    #enrolled the first instrument 
    front_desk_enrol(new_student.id, instrument)
    
    print(f"Front Desk: Successfully registered '{name}' and enrolled them in '{instrument}'.")

def front_desk_enrol(student_id, instrument):
    #use id to find the certain student
    student = find_student_by_id(student_id)
    if student:
        #find the student successfully, add the instrument for the student
        student.enrolled_in.append(instrument)
        print(f"Front Desk: Enrolled student {student_id} in '{instrument}'.")
    else:
        #Can't find the student by ID
        print(f"Error: Student ID {student_id} not found.")


def front_desk_lookup(term):
    #Search both teacher and student using the same search
    print(f"\n--- Performing lookup for '{term}' ---")
    find_students(term)
    find_teachers(term)
def continue_menu():
    #ask the user whether they want to continue
    print("Do you want to continue or quit?")
    print("1. Continue")
    print("q. Quit")
    choice = input("Please enter your choice: ")
    if choice.lower() == 'q':
        print("thank you for using MSMS, GOODBYE!")
        #Exit the system
        return False
    #Continue
    return True

def main():
    """Runs the main interactive menu for the receptionist."""
    #loop, if the user does not quit, it will not exit by itself
    while True:
        #main menu
        print("\n ===== Music School Front Desk =====")
        print("1. Register New Student")
        print("2. Enrol Existing Student")
        print("3. Lookup Student or Teacher")
        print("4. (Admin) List all Students")
        print("5. (Admin) List all Teachers")
        print("6. Register New teacher")
        print("q. Quit")
        
        choice = input("Please enter your choice: ")
        #register new student
        if choice == '1':
            print("\n ===Register New Student===")
            #Input Student Name and the first instrument to enrol in
            name = input("Please enter student name: ")
            instrument = input("Please enter instrument to enrol in: ")
            #Make a confirmation before register
            print("Student Name:",name)
            print("The instrument to enrol in:", instrument)
            print("Is this correct? (y if yes)")
            #Enter the choice
            choice = input("Please enter: ")
            if choice.lower() == "y":
                #Make registeration with the function we made before
                front_desk_register(name, instrument)
            else:
                #Cancel the progress
                print("The student is NOT registered")
            if not continue_menu():
                break
        #enrol existing student
#enrol existing student
        elif choice == '2':
            print("\n ===Enrol Existing Student===")
            try:
                student_id = int(input("Please enter student ID: "))
                #search the student ID exist first
                if find_student_by_id(student_id) is None:
                    raise ValueError
                #search the information of the student before enrolment
                find_students(str(student_id))
                print("Is this student? (y for yes)")
                #Make confirmation
                choice = input("Please enter your choice: ") 
                if choice.lower() == "y":
                    instrument = input("Please enter instrument to enrol in: ")
                    front_desk_enrol(student_id, instrument)
                else:
                    print("The enrolment progress is CANCELLED.")
            #cancel the progress if the student ID don't exist
            except ValueError:
                print("Invalid ID. Please enter a valid and existing number.")
                
            if not continue_menu():
                break
        #Lookup Student or Teachers
        elif choice == '3':
            print("\n ===Lookup Student or Teacher===")
            term = input("Please enter search term: ")
            front_desk_lookup(term)
            if not continue_menu():
                break
        #List all students
        elif choice == '4':
            print("\n ===Students List===")
            list_students()
            if not continue_menu():
                break
        #List all Teachers
        elif choice == '5':
            print("\n ===Teachers List===")
            list_teachers()
            if not continue_menu():
                break
        #Exit the system
        elif choice.lower() == 'q':
            print("thank you for using MSMS, GOODBYE!")
            break
        #Invalid choice
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    add_teacher("Dr. Keys", "Piano")
    add_teacher("Ms. Fret", "Guitar")
    main()