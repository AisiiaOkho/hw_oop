class Student:
    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}

    def add_courses(self, course_name):
        self.finished_courses.append(course_name)

    def rate_lecturer(self, lecturer, course, grade):
        if (
            isinstance(lecturer, Lecturer)
            and course in self.courses_in_progress
            and course in lecturer.courses_attached
        ):
            if 1 <= grade <= 10:
                if course in lecturer.grades:
                    lecturer.grades[course] += [grade]
                else:
                    lecturer.grades[course] = [grade]
            else:
                return "Ошибка: оценка должна быть от 1 до 10"
        else:
            return "Ошибка: студент не может оценивать лектора по этому курсу"

    def average_grade(self):
        average = (
            sum(sum(grades) for grades in self.grades.values())
            / sum(len(grades) for grades in self.grades.values())
            if self.grades
            else 0
        )
        return round(average, 2)

    def __str__(self):
        return f'Имя: {self.name}\nФамилия: {self.surname}\nСредняя оценка за домашние задания: {self.average_grade()}\nКурсы в процессе изучения: {", ".join(self.courses_in_progress)}\nЗавершенные курсы: {", ".join(self.finished_courses)}'

    def __eq__(self, other):
        if isinstance(other, Student):
            return self.average_grade() == other.average_grade()
        else:
            return NotImplemented

    def __gt__(self, other):
        if isinstance(other, Student):
            return self.average_grade() > other.average_grade()
        else:
            return NotImplemented


class Mentor:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []


class Lecturer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.grades = {}

    def average_grade(self):
        average = (
            sum([sum(grades) for grades in self.grades.values()])
            / sum([len(grades) for grades in self.grades.values()])
            if sum([len(grades) for grades in self.grades.values()]) > 0
            else 0
        )
        return round(average, 2)

    def __str__(self):
        return f"Имя: {self.name}\nФамилия: {self.surname}\nСредняя оценка за лекции: {self.average_grade()}"

    def __eq__(self, other):
        if isinstance(other, Lecturer):
            return self.average_grade() == other.average_grade()
        else:
            return NotImplemented

    def __gt__(self, other):
        if isinstance(other, Lecturer):
            return self.average_grade() > other.average_grade()
        else:
            return NotImplemented


class Reviewer(Mentor):
    def rate_hw(self, student, course, grade):
        if (
            isinstance(student, Student)
            and course in self.courses_attached
            and course in student.courses_in_progress
        ):
            if course in student.grades:
                student.grades[course] += [grade]
            else:
                student.grades[course] = [grade]
        else:
            return "Ошибка"

    def __str__(self):
        return f"Имя: {self.name}\nФамилия: {self.surname}"


def average_student_grade(students, course):
    course_grades = []
    for student in students:
        if course in student.grades:
            course_grades.extend(student.grades[course])
    if course_grades:
        average_course_grade = sum(course_grades) / len(course_grades)
        return round(average_course_grade, 2)
    return None


def average_lecturer_grade(lecturers, course):
    course_grades = []
    for lecturer in lecturers:
        if course in lecturer.grades:
            course_grades.extend(lecturer.grades[course])
    if course_grades:
        average_lecturer_grade = sum(course_grades) / len(course_grades)
        return round(average_lecturer_grade, 2)
    return None
