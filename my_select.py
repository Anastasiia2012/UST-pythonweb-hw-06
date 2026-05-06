from sqlalchemy import func, desc
from db import SessionLocal
from models import Student, Grade, Subject, Teacher, Group, student_subject


def select_1():
    session = SessionLocal()
    result = (
        session.query(
            (Student.first_name + " " + Student.last_name).label("student_name"),
            func.round(func.avg(Grade.grade), 2).label("avg_grade"),
        )
        .join(Grade, Grade.student_id == Student.id)
        .group_by(Student.id, Student.first_name, Student.last_name)
        .order_by(desc("avg_grade"))
        .limit(5)
        .all()
    )
    session.close()
    return result


def select_2(subject_id):
    session = SessionLocal()
    result = (
        session.query(
            (Student.first_name + " " + Student.last_name).label("student_name"),
            func.round(func.avg(Grade.grade), 2).label("avg_grade"),
        )
        .join(Grade, Grade.student_id == Student.id)
        .filter(Grade.subject_id == subject_id)
        .group_by(Student.id, Student.first_name, Student.last_name)
        .order_by(desc("avg_grade"))
        .first()
    )
    session.close()
    return result


def select_3(subject_id):
    session = SessionLocal()
    result = (
        session.query(
            Group.name.label("group_name"),
            func.round(func.avg(Grade.grade), 2).label("avg_grade"),
        )
        .join(Student, Student.group_id == Group.id)
        .join(Grade, Grade.student_id == Student.id)
        .filter(Grade.subject_id == subject_id)
        .group_by(Group.id, Group.name)
        .all()
    )
    session.close()
    return result


def select_4():
    session = SessionLocal()
    result = session.query(func.round(func.avg(Grade.grade), 2)).scalar()
    session.close()
    return result


def select_5(teacher_id):
    session = SessionLocal()
    result = session.query(Subject.name).filter(Subject.teacher_id == teacher_id).all()
    session.close()
    return result


def select_6(group_id):
    session = SessionLocal()
    result = (
        session.query(
            (Student.first_name + " " + Student.last_name).label("student_name")
        )
        .filter(Student.group_id == group_id)
        .order_by(Student.last_name, Student.first_name)
        .all()
    )
    session.close()
    return result


def select_7(group_id, subject_id):
    session = SessionLocal()
    result = (
        session.query(
            (Student.first_name + " " + Student.last_name).label("student_name"),
            Grade.grade,
            Grade.date_received,
        )
        .join(Grade, Grade.student_id == Student.id)
        .filter(Student.group_id == group_id, Grade.subject_id == subject_id)
        .all()
    )
    session.close()
    return result


def select_8(teacher_id):
    session = SessionLocal()
    result = (
        session.query(
            Subject.name.label("subject_name"),
            func.round(func.avg(Grade.grade), 2).label("avg_grade"),
        )
        .join(Grade, Grade.subject_id == Subject.id)
        .filter(Subject.teacher_id == teacher_id)
        .group_by(Subject.id, Subject.name)
        .all()
    )
    session.close()
    return result


def select_9(student_id):
    session = SessionLocal()
    result = (
        session.query(Subject.name)
        .join(student_subject, student_subject.c.subject_id == Subject.id)
        .filter(student_subject.c.student_id == student_id)
        .all()
    )
    session.close()
    return result


def select_10(student_id, teacher_id):
    """
    Subjects that a specific teacher teaches to a specific student.
    Link goes: Student -> student_subject -> Subject -> Teacher
    (NOT through Grade directly — avoids logical errors in complex cases).
    """
    session = SessionLocal()
    result = (
        session.query(Subject.name)
        .join(student_subject, student_subject.c.subject_id == Subject.id)
        .join(Teacher, Teacher.id == Subject.teacher_id)
        .filter(
            student_subject.c.student_id == student_id,
            Teacher.id == teacher_id,
        )
        .all()
    )
    session.close()
    return result
