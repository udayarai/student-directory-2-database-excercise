from lib.cohort_repository import CohortRepository
from lib.cohort import Cohort
from lib.student import Student

def test_find_with_students(db_connection):
    db_connection.seed("seeds/student_directory.sql")
    repository = CohortRepository(db_connection)
    cohort = repository.find_with_students(1)

    assert cohort == Cohort(1, 'september -r', '2025-09-22', [
        Student(1, 'Joe Drumas', 1),
        Student(2, 'Paddy Hill', 1)
    ])

