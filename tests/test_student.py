from lib.student import Student


def test_student_instantiates_correctly():
    student = Student("Harry", 1)
    assert student.student_name =="Harry"
    assert student.cohort_id == 1

def test_student_formats_nicely():
    student = Student("Harry", 1)
    assert str(student) == "Student(Harry, 1)"

def test_same_student_object():
    student1 = Student("Harry", 1)
    student2 = Student("Harry", 1)
    assert student1 == student2