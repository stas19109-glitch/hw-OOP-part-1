class Student:
    def __init__(self, name, surname, gendr='none'):
        self.name = name
        self.surname = surname
        self.gender = gendr
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}

    def add_finished_course(self, course_name):
        self.finished_courses.append(course_name)

    def rate_lecture(self, lecture: Lecturer, course_name: str, grade: int):
        if isinstance(lecture, Lecturer) and course_name in self.courses_in_progress \
                 and course_name in lecture.courses_attached:
            if course_name in lecture.grades:
                lecture.grades[course_name] += [grade]
            else:
                lecture.grades[course_name] = [grade]
        else:
            return 'Error'

    def __get_average_grade(self) -> float:
        __sum_grades = 0
        __count_courses = 0
        for course in self.grades.keys():
            __tmp_sum = sum(self.grades[course])
            __tmp_count = len(self.grades[course])
            __sum_grades += __tmp_sum
            __count_courses += __tmp_count
        if __count_courses == 0:
            return 0
        av = round(__sum_grades / __count_courses, 1)
        return av

    def __str__(self):
        return (f'Имя: {self.name}\nФамилия:{self.surname}\nСредняя оценка за домашнее задание: {self.__get_average_grade()}'
                f'\nКурсы в процессе изучения: {', '.join(self.courses_in_progress)}'
                f'\nЗавершенные курсы: {', '.join(self.finished_courses)}')

    def __eq__(self, other):
        return self.__get_average_grade() == other.__get_average_grade()

    def __lt__(self, other):
        return self.__get_average_grade() < other.__get_average_grade()

class Mentor:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []

    def add_course(self, course):
        self.courses_attached.append(course)

    def remove_course(self, course):
        self.courses_attached.remove(course)

    def get_courses_attached(self):
        return self.courses_attached

    def __str__(self):
        return f'Hi, my name is {self.name} {self.surname}'

class Lecturer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.grades = {}
        self.courses_attached = []

    def __get_average_grade(self)->float:
        __sum_grades = 0
        __count_courses = 0
        for course in self.grades.keys():
            __tmp_sum = sum(self.grades[course])
            __tmp_count = len(self.grades[course])
            __sum_grades += __tmp_sum
            __count_courses += __tmp_count
        if __count_courses == 0:
            return 0
        av = round(__sum_grades / __count_courses, 1)
        return av

    def __str__(self):
        return f'Имя: {self.name}\nФамилия: {self.surname}\nСредняя оценка за лекции: {self.__get_average_grade()}'

    def __eq__(self, other):
        return self.__get_average_grade() == other.__get_average_grade()

    def __lt__(self, other):
        return self.__get_average_grade() < other.__get_average_grade()

class Reviewer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)

    def rate_hw(self, student, course, grade):
        if isinstance(student, Student) and course in self.courses_attached \
                and course in student.courses_in_progress:
            if course in student.grades:
                student.grades[course] += [grade]
            else:
                student.grades[course] = [grade]
        else:
            return 'Error'
            #raise ValueError('student or course not attached')

    def add_course(self, course):
        self.courses_attached.append(course)

    def remove_course(self, course):
        self.courses_attached.remove(course)

    def get_courses_attached(self):
        return self.courses_attached

    def __str__(self):
        return f'Имя: {self.name}\nФамилия: {self.surname}'

def avg_grades_students(students: list, course_name: str):
    sum_avg_stud = 0
    for student in students:
        if isinstance(student, Student):
            lst_grades = student.grades.get(course_name, 0)
            if not type(lst_grades) == list:
                continue
            tmp_avg = sum(lst_grades) / len(lst_grades)
            sum_avg_stud += tmp_avg
        else:
            continue
    return sum_avg_stud / len(students)

def avg_grades_lecturer(lecturers: list, course_name: str):
    sum_avg_stud = 0
    for lecturer in lecturers:
        if isinstance(lecturer, Lecturer):
            lst_grades = lecturer.grades.get(course_name, 0)
            if not type(lst_grades) == list:
                continue
            tmp_avg = sum(lst_grades) / len(lst_grades)
            sum_avg_stud += tmp_avg
        else:
            continue
    return sum_avg_stud / len(lecturers)


if __name__ == '__main__':

    # Task 1 from homeWork
    print('Task 1 from homeWork')
    lecturer = Lecturer('Иван', 'Иванов')
    reviewer = Reviewer('Пётр', 'Петров')
    print(isinstance(lecturer, Mentor))  # True
    print(isinstance(reviewer, Mentor))  # True
    print(lecturer.courses_attached)  # []
    print(reviewer.courses_attached)  # []
    print('='*50)

    # Task 2 from homeWork
    print('Task 2 from homeWork')
    lecturer = Lecturer('Иван', 'Иванов')
    reviewer = Reviewer('Пётр', 'Петров')
    student = Student('Алёхина', 'Ольга', 'Ж')

    student.courses_in_progress += ['Python', 'Java']
    lecturer.courses_attached += ['Python', 'C++']
    reviewer.courses_attached += ['Python', 'C++', 'Java']

    print(student.rate_lecture(lecturer, 'Python', 7))  # None
    print(student.rate_lecture(lecturer, 'Python', 8))
    print(student.rate_lecture(lecturer, 'Java', 8))  # Ошибка
    print(student.rate_lecture(lecturer, 'С++', 8))  # Ошибка
    print(student.rate_lecture(reviewer, 'Python', 6))  # Ошибка

    print(lecturer.grades)  # {'Python': [7]}
    print('=' * 50)

    # Task 3 from homeWork
    print('Task 3 from homeWork')

    reviewer.rate_hw(student, 'Python', 7)
    reviewer.rate_hw(student, 'Python', 10)
    reviewer.rate_hw(student, 'Java', 8)
    student.add_finished_course('Введение в программирование')

    print(reviewer)
    print('-' * 50)
    print(lecturer)
    print('-' * 50)
    print(student)
    print('=' * 50)

    # Task 4 from homeWork
    print('Task 4 from homeWork')

    lecturer2 = Lecturer('Николай', 'Огурцов')
    reviewer2 = Reviewer('Федр', 'Ямщик')
    student2 = Student('Крючков', 'Сергей', 'М')

    student2.courses_in_progress += ['Python', '1С']
    lecturer2.courses_attached += ['Python', '1С']
    reviewer2.courses_attached += ['Python', '1С']

    reviewer2.rate_hw(student2, 'Python', 6)
    reviewer2.rate_hw(student2, 'Python', 5)
    reviewer2.rate_hw(student2, '1С', 9)

    student2.add_finished_course('Введение в программирование')

    print(student2.rate_lecture(lecturer2, 'Python', 7))
    print(student2.rate_lecture(lecturer2, 'Python', 9))
    print(student2.rate_lecture(lecturer2, '1С', 9))

    print(reviewer2)
    print('-' * 50)
    print(lecturer2)
    print('-' * 50)
    print(student2)
    print('=' * 50)

    print(lecturer == lecturer2)
    print(lecturer < lecturer2)
    print(lecturer > lecturer2)
    print(student == student2)
    print(student < student2)
    print(student > student2)

    lst = [student, student2]
    avg_s = avg_grades_students(lst, 'Python')
    print(f'Средняя оценка студнетов по курсу = {avg_s}')
    lst2 = [lecturer, lecturer2]
    avg_l = avg_grades_lecturer(lst2, 'Python')
    print(f'Средняя оценка лекторов по курсу = {avg_l}')










