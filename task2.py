
students_math_results = [
{"name": "Олександр", "scores": {"Calculus": 85,
"Algebra": 90, "Discrete Math": 78}},
{"name": "Марія", "scores": {"Calculus": 65, "Algebra":
55, "Discrete Math": 70}},
{"name": "Іван", "scores": {"Calculus": 92, "Algebra": 88,
"Discrete Math": 95}},
{"name": "Анна", "scores": {"Calculus": 45, "Algebra": 60,
"Discrete Math": 50}}
]

def get_successful_students(students_list, passing_score=60):
    result = {}
    for student in students_list:
        scores = student["scores"].values()
        failed = 0
        for score in scores:
            if score <= passing_score:
                failed += 1
        if failed == 0:
            avg = sum(scores) / len(scores)
            result[student["name"]] = round(avg, 2)
    return result
print(get_successful_students(students_math_results))