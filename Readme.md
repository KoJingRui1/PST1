Please read this before using the program.

This is a Music School Management System (MSMS), which helps a music school to manage their students and teachers with it.  This program is still at it's foundation version, so it might have some problems, sorry for the inconvenient.  

This program is built base on python version 3.10.11, it is best to use the same version of python to use this app.

This program is made by Ko Jing Rui from Monash University Malaysia, this is my FIT1056 individual project.

The github link is https://github.com/KoJingRui1/PST1

To start the program, open the MSMS.py file, ignore the main.py file.

===== Music School Front Desk =====
1. Register New Student
2. Enrol Existing Student
3. Lookup Student or Teacher
4. (Admin) List all Students
5. (Admin) List all Teachers
q. Quit
Please enter your choice:

This is the main menu you will see, you can use the program by entering your choice with the responding number, as an example, enter 1 and press enter to register for a new student. 

The first function is for you to register for a student, enter student name and the instrument they enrolled to register for the student, the student will get an unique ID.  You should check the student information before register for them. For confirmation, just enter y, and press any other key to cancel.  Because this is an early version of the program, there isn't a function to delete any student's that register, sorry for that.

The second function is the enrol existing student, you can enroll an instrument for any of the students that had been register, just need to enter their ID, and enrolled for them.  To search for their ID, just use the third or the fourth function.  Same as the first function, make a confirmation before confirm, enter y to continue, and enter any other key to cancel.  Don't enrol for the wrong student.

The third function is to find a student or a teacher with their ID, name, speciality or instrument that they are enrolled in, just use it to search any students or teachers in the school.

The fourth and the fifth function is for you to get all the students or the teachers in the list.

Press q to quit the program.

After you finish every function, there will be a question asking if you want to quit the program or continue.  Actually you can enter anything except q to quit, but if you really don't know what to enter, just enter 1.  If you want to continue, you will go to the main menu.

The registration for the teachers are not provided, please go to the end of the file and you will see a code like this.  

```python
if __name__ == "__main__":
    add_teacher("Dr. Keys", "Piano")
    add_teacher("Ms. Fret", "Guitar")
    main()
```

This is just a front_desk program, so add a teacher by using the front desk is not available, so just adding codes here, as an example, if there is one teacher in the class name Dr. John and his speciality is Violin, just add:

```python
if __name__ == "__main__": 
    add_teacher("Dr. John", "Violin") 
    main()
```
and that is the best way to add new teachers  


That's all, please enjoy the program.