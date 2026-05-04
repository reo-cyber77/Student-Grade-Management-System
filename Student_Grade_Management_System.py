def add_student(list_of_students_record, student_name, subjects_data):
    student_record = {
        'name': student_name,
        'grades_info': subjects_data
    }
    list_of_students_record.append(student_record)
    print('Student added successfully!')

def view_student_grades(list_of_students_record):
    if not list_of_students_record:
        print('No student records found.')
        return
    
    print('\nStudent Records:')
    for student in list_of_students_record:
        print(f"Name: {student['name']}")
        for subject, grade in student['grades_info'].items():
            print(f"  - {subject}: {grade}")

def update_student_grades(list_of_students_record, student_name, subject_name, new_grade):
    for student in list_of_students_record:
        if student['name'] == student_name:
            if subject_name in student['grades_info']:
                student['grades_info'][subject_name] = new_grade
                print('Grade updated successfully!')
                return
            else:
                print('Subject not found.')
                return
    print('Student record not found.')

def delete_student(list_of_students_record, student_name):
    for record in list_of_students_record:
        if record['name'] == student_name:
            list_of_students_record.remove(record)
            print('Student record deleted successfully!')
            return
    print('Student Record not found.')

def calculate_average_grade(list_of_students_record, student_name):
    for student in list_of_students_record:
        if student['name'] == student_name:
            grades = student['grades_info'].values()
            if grades:
                avg = sum(grades) / len(grades)
                print(f'Average grade for {student_name} is: {avg:.2f}')
                return
    print('Student record not found.')

student_record_list = []

while True:
    print('\n1. Add student\n2. View records\n3. Update grade\n4. Delete student\n5. Average grade\n6. Exit')
    choice = input('Enter choice (1-6): ')

    if choice == '1':
        name = input('Enter student name: ')
        no_of_subjects = int(input('Enter number of subjects: '))
        subjects_dict = {} 
        for i in range(no_of_subjects):
            subject = input(f'Enter subject {i + 1} name: ')
            grade = int(input(f'Enter grade for {subject}: '))
            subjects_dict[subject] = grade
        add_student(student_record_list, name, subjects_dict)

    elif choice == '2':
        view_student_grades(student_record_list)

    elif choice == '3':
        name = input('Enter student name: ')
        subject = input('Enter subject: ')
        new_val = int(input('Enter new grade: '))
        update_student_grades(student_record_list, name, subject, new_val)

    elif choice == '4':
        name = input('Enter student name: ')
        delete_student(student_record_list, name)

    elif choice == '5':
        name = input('Enter student name: ')
        calculate_average_grade(student_record_list, name)

    elif choice == '6':
        print('Goodbye!')
        break





















print('Welcome to Student Grade Management System')
print('Please select an option:')
print('1. Add a student')
print('2. View student grades')
print('3. Update student grades')
print('4. Delete a student')
print('5.Calculate average grade')
print('6. Exit')
student_record_list = []
while True:
    choice = input('Enter your choice (1-6):')
    if choice == '1':
        name = input('Enter student name:')
        no_of_subjects = int(input('Enter number of subjects:'))
        for number_of_subject in range(no_of_subjects):
            subject = input(f'Enter subject {number_of_subject + 1} name:')
            grade = int(input('Enter student grade:'))
        add_student(student_record_list, name, grade, subject)
    elif choice == '2':
        view_student_grades(student_record_list)
    elif choice == '3':
        name = input('Enter student name:')
        subject = input('Enter subject name:')
        student_new_grade = int(input('Enter new grade:'))
        update_student_grades(student_record_list, name, subject, student_new_grade)
    elif choice == '4':
        name = input('Enter student name: ')
        delete_student(student_record_list, name)
    elif choice == '5':
        calculate_average_grade(student_record_list)
    elif choice == '6':
        print('Exiting the system. Goodbye!')
        break
    
