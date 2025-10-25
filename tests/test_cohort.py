from lib.cohort import Cohort

def test_cohort_instantiates():
    cohort = Cohort(1, "september_foundations_r", "2025-09-22")
    assert cohort.id == 1
    assert cohort.cohort_name == "september_foundations_r"
    assert cohort.cohort_starting_date == "2025-09-22"
    assert cohort.students == []

def test_cohort_formats_in_a_nice_string():
    cohort = Cohort(1, "september_foundations_r", "2025-09-22")
    assert str(cohort) == "Cohort(1, september_foundations_r, 2025-09-22, [])"  

def test_cohort_same_cohort_object():
    cohort1 = Cohort(1, "september_foundations_r", "2025-09-22")
    cohort2 = Cohort(1, "september_foundations_r", "2025-09-22")
    assert cohort1 == cohort2


