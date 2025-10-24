-- The job of this file is to reset all of our important database tables.
-- And add any data that is needed for the tests to run.
-- This is so that our tests, and application, are always operating from a fresh
-- database state, and that tests don't interfere with each other.

-- First, we must delete (drop) all our tables
DROP TABLE IF EXISTS cohorts CASCADE;
DROP SEQUENCE IF EXISTS cohorts_id_seq;
DROP TABLE IF EXISTS students;
DROP SEQUENCE IF EXISTS students_id_seq;

-- Create the table without the foreign key first.
CREATE TABLE cohorts (
    id SERIAL PRIMARY KEY,
    cohort_name text,
    cohort_starting_date date
);

-- Then the table with the foreign key second.
CREATE TABLE students (
    id SERIAL PRIMARY KEY,
    student_name text,
    -- The foreign key name is always {other_table_singular}_id
    cohort_id int,
    constraint fk_cohort foreign key(cohort_id)
    references cohorts(id)
    on delete cascade
);

INSERT INTO cohorts (cohort_name, cohort_starting_date) VALUES('september -r', '2025-09-22');
INSERT INTO cohorts (cohort_name, cohort_starting_date) VALUES('september -1', '2025-09-22');
INSERT INTO cohorts (cohort_name, cohort_starting_date) VALUES('september -q', '2025-09-22');
INSERT INTO cohorts (cohort_name, cohort_starting_date) VALUES('september -v', '2025-09-22');

INSERT INTO students (student_name, cohort_id) VALUES('Joe Drumas', 1);
INSERT INTO students (student_name, cohort_id) VALUES('Paddy Hill', 1);
INSERT INTO students (student_name, cohort_id) VALUES('Joas Gulible', 2);
INSERT INTO students (student_name, cohort_id) VALUES('Qasim AKbar', 3);
INSERT INTO students (student_name, cohort_id) VALUES('Josh Hart', 4);