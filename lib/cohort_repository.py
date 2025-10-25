from lib.student import Student
from lib.cohort import Cohort

class CohortRepository:
    def __init__(self, db_connection):
        self.db_connection = db_connection

    def find_with_students(self, cohort_id):
        rows = self.db_connection.execute(
            "SELECT cohorts.id as cohort_id, cohort_name, cohort_starting_date, students.id as student_id, students.student_name " \
            "FROM cohorts JOIN students ON cohorts.id = students.cohort_id " \
            "WHERE cohorts.id = %s", [cohort_id]
        )
        
        students = []

        for row in rows:
            student = Student(row["student_id"], row["student_name"], row["cohort_id"])
            students.append(student)
        #print(rows)
        return Cohort(rows[0]["cohort_id"], str(rows[0]["cohort_name"]), str(rows[0]["cohort_starting_date"]), students)
        
