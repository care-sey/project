import json

try: 
    with open('student.json', 'r') as file:
        student = json.load(file)

    print(f'Student name: {student["name"]}')
    print(f'Student Age: {student["age"]}')
    print(f'Student Course: {student["course"]}')
    print()
    print("Student record loaded succesfully!")

except FileNotFoundError:
    print("Student file not found.")

except json.JSONDecodeError:
    print("Student file is empty")