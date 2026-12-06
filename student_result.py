# Student Result Management System

def validate_marks(marks):
    if not marks:
        raise ValueError("Marks cannot be empty")

    for mark in marks:
        if not isinstance(mark, (int, float)) or isinstance(mark, bool):
            raise ValueError("Marks must be numbers")

        if mark < 0 or mark > 100:
            raise ValueError("Marks must be between 0 and 100")

    return True


def calculate_average(marks):
    validate_marks(marks)
    return sum(marks) / len(marks)


def calculate_grade(average):
    if average >= 90:
        return "A"
    elif average >= 75:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= 40:
        return "D"
    else:
        return "F"


def get_result(marks):
    average = calculate_average(marks)
    grade = calculate_grade(average)

    status = "Pass" if average >= 40 else "Fail"

    return {
        "average": average,
        "grade": grade,
        "status": status
    }