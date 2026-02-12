class Mentor:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []


class Lecturer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.grades = {}

    def _get_avg_grade(self):
        if not self.grades:
            return 0
        all_grades = [grade for grades in self.grades.values() for grade in grades]
        return sum(all_grades) / len(all_grades)

    def __str__(self):
        return (f"Имя: {self.name}\n"
                f"Фамилия: {self.surname}\n"
                f"Средняя оценка за лекции: {self._get_avg_grade():.1f}")

    def __lt__(self, other):
        if not isinstance(other, Lecturer):
            return "Сравнение некорректно"
        return self._get_avg_grade() < other._get_avg_grade()


class Reviewer(Mentor):
    def rate_hw(self, student, course, grade):
        if isinstance(student, Student) and course in self.courses_attached and course in student.courses_in_progress:
            if course in student.grades:
                student.grades[course] += [grade]
            else:
                student.grades[course] = [grade]
        else:
            return 'Ошибка'

    def __str__(self):
        return f"Имя: {self.name}\nФамилия: {self.surname}"


class Student:
    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}

    def rate_lecture(self, lecturer, course, grade):
        if (isinstance(lecturer, Lecturer) and
            course in self.courses_in_progress and
            course in lecturer.courses_attached):
            if course in lecturer.grades:
                lecturer.grades[course] += [grade]
            else:
                lecturer.grades[course] = [grade]
        else:
            return 'Ошибка'

    def _get_avg_grade(self):
        if not self.grades:
            return 0
        all_grades = [grade for grades in self.grades.values() for grade in grades]
        return sum(all_grades) / len(all_grades)

    def __str__(self):
        in_progress = ", ".join(self.courses_in_progress)
        finished = ", ".join(self.finished_courses)
        return (f"Имя: {self.name}\n"
                f"Фамилия: {self.surname}\n"
                f"Средняя оценка за домашние задания: {self._get_avg_grade():.1f}\n"
                f"Курсы в процессе изучения: {in_progress}\n"
                f"Завершенные курсы: {finished}")

    def __lt__(self, other):
        if not isinstance(other, Student):
            return "Сравнение некорректно"
        return self._get_avg_grade() < other._get_avg_grade()


# --- Функции для подсчета средних (Задание №4) ---

def avg_hw_grade_all(students, course):
    all_grades = []
    for student in students:
        if course in student.grades:
            all_grades.extend(student.grades[course])
    return sum(all_grades) / len(all_grades) if all_grades else 0

def avg_lecture_grade_all(lecturers, course):
    all_grades = []
    for lecturer in lecturers:
        if course in lecturer.grades:
            all_grades.extend(lecturer.grades[course])
    return sum(all_grades) / len(all_grades) if all_grades else 0


# --- Полевые испытания ---

# Создаем объекты
student_1 = Student('Ruoy', 'Eman', 'm')
student_1.courses_in_progress += ['Python', 'Git']
student_1.finished_courses += ['Введение в программирование']

student_2 = Student('Ольга', 'Алехина', 'f')
student_2.courses_in_progress += ['Python']

lecturer_1 = Lecturer('Иван', 'Иванов')
lecturer_1.courses_attached += ['Python']

lecturer_2 = Lecturer('Мария', 'Петрова')
lecturer_2.courses_attached += ['Python', 'Git']

reviewer_1 = Reviewer('Петр', 'Сидоров')
reviewer_1.courses_attached += ['Python']

reviewer_2 = Reviewer('Анна', 'Кузнецова')
reviewer_2.courses_attached += ['Git', 'Python']

# Выставляем оценки
reviewer_1.rate_hw(student_1, 'Python', 10)
reviewer_1.rate_hw(student_2, 'Python', 8)
reviewer_2.rate_hw(student_1, 'Git', 9)

student_1.rate_lecture(lecturer_1, 'Python', 10)
student_1.rate_lecture(lecturer_2, 'Git', 10)
student_2.rate_lecture(lecturer_1, 'Python', 9)

# Вывод информации (Задание №3)
print("Проверяющие:\n", reviewer_1, "\n")
print("Лекторы:\n", lecturer_1, "\n")
print("Студенты:\n", student_1, "\n")

# Сравнение (Задание №3)
print(f"Студент 1 лучше Студента 2? {student_1 > student_2}")
print(f"Лектор 1 лучше Лектора 2? {lecturer_1 > lecturer_2}\n")

# Функции (Задание №4)
students_list = [student_1, student_2]
lecturers_list = [lecturer_1, lecturer_2]

print(f"Средний балл студентов по Python: {avg_hw_grade_all(students_list, 'Python')}")
print(f"Средний балл лекторов по Python: {avg_lecture_grade_all(lecturers_list, 'Python')}")