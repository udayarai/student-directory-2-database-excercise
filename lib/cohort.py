class Cohort:
    def __init__(self, id, cohort_name, cohort_starting_date, students=None):
        self.id = id
        self.cohort_name = cohort_name
        self.cohort_starting_date = cohort_starting_date
        self.students = students or []

    def __repr__(self):
        return f"Cohort({self.id}, {self.cohort_name}, {self.cohort_starting_date}, {self.students})"
    
    def __eq__(self, other):
        return isinstance(other, Cohort) and self.__dict__ == other.__dict__