class Student:
    def __init__(self, student_name, cohort_id):
        self.student_name = student_name
        self.cohort_id = cohort_id

    def __repr__(self):
        return f"Student({self.student_name}, {self.cohort_id})"     
    
    def __eq__(self, other):
        return self.__dict__ == self.__dict__