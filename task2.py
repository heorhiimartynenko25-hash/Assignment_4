def get_successful_students(students_list:list, passing_score=60) -> dict[str, int]:
    """

    :param students_list: Список студентів для аналізу оцінок
    :param passing_score: Прохідний бал, за яким відбувається відбір
    :return: Словник, де ключ - ім'я студента, що пройшов відбір, а значення - його середній бал, округлений до сотих.
    """
    out = {}
    checker = True
    for student in students_list:
        scores = student["scores"].values()
        average_score = 0
        for score in scores:
            if score < passing_score:
                checker = False
                break
            average_score += score
        if checker:
            average_score = round(average_score / len(scores), 2)
            out[student["name"]] = average_score
        checker = True

    return out


students_math_results = [
{"name": "Олександр", "scores": {"Calculus": 85, "Algebra": 90, "Discrete Math": 78}},
{"name": "Марія", "scores": {"Calculus": 65, "Algebra": 55, "Discrete Math": 70}},
{"name": "Іван", "scores": {"Calculus": 92, "Algebra": 88, "Discrete Math": 95}},
{"name": "Анна", "scores": {"Calculus": 45, "Algebra": 60, "Discrete Math": 50}}
]

print(get_successful_students(students_math_results))