students=[
    {"name":"Isaac","math":80,"english":75,"science":81},
      {"name": "Mary", "math": 90, "english": 85, "science": 88},
    {"name": "John", "math": 60, "english": 70, "science": 65}
]

def get_student_average(student_name: str):
    for student in students:
        if student["name"].lower()==student_name.lower():
            marks = [
                student["math"],
                student["english"],
                student["science"]
            ]

            average = sum(marks) / len(marks)

            return {
                "name": student["name"],
                "average": average
            }
        return {"error":"student not found"}

def get_all_students():
    return students

def get_student_subject_marks(student_name: str):
    for student in students:
        if student['name'].lower()==student_name.lower():
            return {
                "student": student['name'],
                "subjects":{
                    "Mathematics":student["math"],
                    "English": student["english"],"Science":student["science"]
                }
            }

        return {"error":"Student not found"}
#we have created two tools
    #get_student_average()-retrieves a stuidents average
    #get_all_students()-retrieves all student records