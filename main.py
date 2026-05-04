import argparse
from db import SessionLocal
from models import Teacher

parser = argparse.ArgumentParser()
parser.add_argument("-a", "--action")
parser.add_argument("-m", "--model")
parser.add_argument("-n", "--name")
parser.add_argument("--id", type=int)

args = parser.parse_args()
session = SessionLocal()

if args.action == "create" and args.model == "Teacher":
    teacher = Teacher(name=args.name)
    session.add(teacher)
    session.commit()

elif args.action == "list" and args.model == "Teacher":
    print(session.query(Teacher).all())

elif args.action == "remove":
    obj = session.get(Teacher, args.id)
    session.delete(obj)
    session.commit()

session.close()
