from models import Subject, Student, Teacher


def test_add_student(db_session):
    student = Student(
        user_id=999001,
        level="bachelor",
        education_form="full-time",
        subject_id=1,
    )
    db_session.add(student)
    db_session.flush()

    found = db_session.query(Student).filter_by(user_id=999001).first()
    assert found is not None
    assert found.level == "bachelor"
    assert found.education_form == "full-time"


def test_update_subject(db_session):
    subject = Subject(subject_id=999002, subject_title="Old Title")
    db_session.add(subject)
    db_session.flush()

    subject.subject_title = "New Title"
    db_session.flush()

    updated = db_session.query(Subject).filter_by(subject_id=999002).first()
    assert updated is not None
    assert updated.subject_title == "New Title"


def test_delete_teacher(db_session):
    teacher = Teacher(teacher_id=999003, email="delete_me@example.com")
    db_session.add(teacher)
    db_session.flush()

    db_session.delete(teacher)
    db_session.flush()

    deleted = db_session.query(Teacher).filter_by(teacher_id=999003).first()
    assert deleted is None
