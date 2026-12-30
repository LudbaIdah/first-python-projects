student_records = {}

def add_student(name : str, age : int, courses : list):
    
    if name in student_records:
        print(f"Student '{name}' already exists.")
    else:
        student_records[name] = {}
        student_records[name]["age"] = age
        student_records[name]["grades"] = set()
        student_records[name]["courses"] = courses

        print(f"Student '{name}' added successfully.")

def add_grade(name : str, grade : int):
    
    if name not in student_records:
        print(f"Student '{name}' not found.")

    else:
        student_records[name]["grades"].add(grade)
        print(f"Grade {grade} added for student '{name}'.")

def is_enrolled(name : str, course : str):

    if name not in student_records:
        print(f"Student '{name}' not found.")
        return False

    else:
        if course in student_records[name]["courses"]:
            return True
        
        else:
            return False

def calculate_average_grade(name : str):

    sum_of_grades = 0

    if name not in student_records:
        print(f"Student '{name}' not found.")
        return ("None")

    else:
        if len(student_records[name]["grades"]) < 1:
            return False
        
        else:
            for grade in student_records[name]["grades"]:
                sum_of_grades += grade

            avg = sum_of_grades / len(student_records[name]["grades"])

            return avg

def list_students_by_course(course : str):

    found_students = []

    for name, details in student_records.items():
        if course in details["courses"]:
            found_students.append(name)

    return found_students

def filter_top_students(threshold : float):

    mark = 0
    top_students = []

    for name, details in student_records.items():
        
        mark = calculate_average_grade(name)

        if mark > threshold:
            top_students.append(name)

    return top_students