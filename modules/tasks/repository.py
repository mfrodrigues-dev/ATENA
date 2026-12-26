

from database.connection import SessionLocal
from database.models import Task


def create_task(
    title,
    description=None,
    priority="Média",
    due_date=None
):
    db = SessionLocal()

    try:
        task = Task(
            title=title,
            description=description,
            priority=priority,
            due_date=due_date
        )

        db.add(task)
        db.commit()
        db.refresh(task)

        return task

    finally:
        db.close()


def get_all_tasks():
    db = SessionLocal()

    try:
        return db.query(Task).order_by(Task.id.desc()).all()

    finally:
        db.close()


def get_pending_tasks():
    db = SessionLocal()

    try:
        return (
            db.query(Task)
            .filter(Task.completed == False)
            .order_by(Task.id.desc())
            .all()
        )

    finally:
        db.close()


def complete_task(task_id):
    db = SessionLocal()

    try:
        task = db.query(Task).filter(Task.id == task_id).first()

        if task is None:
            return False

        task.completed = True
        db.commit()

        return True

    finally:
        db.close()


def delete_task(task_id):
    db = SessionLocal()

    try:
        task = db.query(Task).filter(Task.id == task_id).first()

        if task is None:
            return False

        db.delete(task)
        db.commit()

        return True

    finally:
        db.close()

