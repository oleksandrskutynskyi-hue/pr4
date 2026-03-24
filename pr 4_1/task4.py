def analyze_students(students):

    def validate_data():
        if not students:
            raise ValueError("Словник порожній")

        for name, grades in students.items():
            if not isinstance(grades, list):
                raise TypeError("Оцінки повинні бути списком")

            if len(grades) == 0:
                raise ValueError("Список оцінок порожній")

            for grade in grades:
                if not isinstance(grade, (int, float)):
                    raise TypeError("Оцінки мають бути числами")

                if grade < 0 or grade > 100:
                    raise ValueError("Оцінки повинні бути від 0 до 100")

    def calculate_student_average():
        averages = {}
        for name, grades in students.items():
            avg = sum(grades) / len(grades)
            averages[name] = round(avg, 1)
        return averages

    def get_passed_students(averages):
        result = {}
        for name, avg in averages.items():
            if avg >= 60:
                result[name] = "Pass"
            else:
                result[name] = "Failed"
        return result

    def sort_student_by_marks(averages):
        return sorted(averages.items(), key=lambda x: x[1], reverse=True)

    def get_failed_students(averages):
        return {name: avg for name, avg in averages.items() if avg < 60}

    def get_top_students(averages):
        return {name: avg for name, avg in averages.items() if avg >= 90}

    validate_data()

    averages = calculate_student_average()

    result = {
        "students avarege": averages,
        "passed students": get_passed_students(averages),
        "top students list": sort_student_by_marks(averages),
        "failed_students": get_failed_students(averages),
        "top_students": get_top_students(averages)
    }

    return result


students = {
    "Ivan": [78, 82, 90],
    "Olena": [45, 60, 55],
    "Petro": [100, 95, 98],
    "Anna": [50, 40, 30],
    "Maria": [70, 75, 80]
}

stats = analyze_students(students)

for key, value in stats.items():
    print(f"{key}: {value}")
