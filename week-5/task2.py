import json

def averages(input_file, output_file):
    with open(input_file, "r", encoding="utf-8") as file:
        students = json.load(file)

    for student in students:
        grades = student["grades"]
        average = int(sum(grades) / len(grades)) if grades else 0
        student["average_grade"] = average

    with open(output_file, "w", encoding="utf-8") as file:
        json.dump(students, file, indent=4)


if __name__ == "__main__":
    averages("students.json", "students_with_average.json")
