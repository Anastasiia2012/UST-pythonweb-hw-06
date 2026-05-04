from sqlalchemy import func, desc
from db import SessionLocal
from models import Student, Grade, Subject, Teacher, Group

def select_1():
    session = SessionLocal()
    result = (
        session.query(Student.name, func.avg(Grade.grade).label("avg_grade"))
        .join(Grade)
        .group_by(Student.id)
        .order_by(desc("avg_grade"))
        .limit(5)
        .all()
    )
    session.close()
    return result

def select_2(subject_id):
    session = SessionLocal()
    result = (
        session.query(Student.name, func.avg(Grade.grade).label("avg_grade"))
        .join(Grade)
        .filter(Grade.subject_id == subject_id)
        .group_by(Student.id)
        .order_by(desc("avg_grade"))
        .first()
    )
    session.close()
    return result

def select_3(subject_id):
    session = SessionLocal()
    result = (
        session.query(Group.name, func.avg(Grade.grade))
        .join(Student)
        .join(Grade)
        .filter(Grade.subject_id == subject_id)
        .group_by(Group.id)
        .all()
    )
    session.close()
    return result

def select_4():
    session = SessionLocal()
    result = session.query(func.avg(Grade.grade)).scalar()
    session.close()
    return result

def select_5(teacher_id):
    session = SessionLocal()
    result = session.query(Subject.name).filter(Subject.teacher_id == teacher_id).all()
    session.close()
    return result

def select_6(group_id):
    session = SessionLocal()
    result = session.query(Student.name).filter(Student.group_id == group_id).all()
    session.close()
    return result

def select_7(group_id, subject_id):
    session = SessionLocal()
    result = (
        session.query(Student.name, Grade.grade)
        .join(Grade)
        .filter(Student.group_id == group_id, Grade.subject_id == subject_id)
        .all()
    )
    session.close()
    return result

def select_8(teacher_id):
    session = SessionLocal()
    result = (
        session.query(func.avg(Grade.grade))
        .join(Subject)
        .filter(Subject.teacher_id == teacher_id)
        .scalar()
    )
    session.close()
    return result

def select_9(student_id):
    session = SessionLocal()
    result = (
        session.query(Subject.name)
        .join(Grade)
        .filter(Grade.student_id == student_id)
        .distinct()
        .all()
    )
    session.close()
    return result

def select_10(student_id, teacher_id):
    session = SessionLocal()
    result = (
        session.query(Subject.name)
        .join(Grade)
        .join(Teacher)
        .filter(Grade.student_id == student_id, Teacher.id == teacher_id)
        .distinct()
        .all()
    )
    session.close()
    return result
