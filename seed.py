import random
from datetime import date, timedelta
from faker import Faker
from db import SessionLocal
from models import Group, Student, Teacher, Subject, Grade

fake = Faker("uk_UA")
session = SessionLocal()

groups = [Group(name=f"Group-{i}") for i in range(1, 4)]
session.add_all(groups)

teachers = [
    Teacher(first_name=fake.first_name(), last_name=fake.last_name())
    for _ in range(5)
]
session.add_all(teachers)

subject_names = [
    "Mathematics", "Physics", "Chemistry", "Biology",
    "History", "Literature", "Computer Science",
]
subjects = [
    Subject(name=subject_names[i], teacher=random.choice(teachers))
    for i in range(7)
]
session.add_all(subjects)

students = []
for _ in range(40):
    student = Student(
        first_name=fake.first_name(),
        last_name=fake.last_name(),
        group=random.choice(groups),
    )
    students.append(student)
session.add_all(students)
session.flush()

# Enroll each student in random subjects
for student in students:
    student.subjects = random.sample(subjects, k=random.randint(3, len(subjects)))

session.commit()

start_date = date(2024, 9, 1)
for student in students:
    for _ in range(random.randint(10, 20)):
        grade = Grade(
            grade=random.randint(60, 100),
            student=student,
            subject=random.choice(student.subjects),
            date_received=start_date + timedelta(days=random.randint(0, 270)),
        )
        session.add(grade)

session.commit()
session.close()
