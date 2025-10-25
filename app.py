from lib.database_connection import DatabaseConnection
from lib.cohort_repository import CohortRepository
import os

class Application():
    def __init__(self):
        # Connect to the database
        self._connection = DatabaseConnection()
        self._connection.connect()

        # Seed with some seed data
        self._connection.seed("seeds/student_directory.sql")

    def run(self):
        os.system("clear")
        print("Welcome to the Student Directory!\n")

        print("1 - View data of one cohort\n")

        while True:
            try:
                user_input = int(input("Enter your choice: "))
                if user_input == 1:
                    print(f"\nHere is the data of cohort no {str(user_input)}:")
                    self.retrieve_one_cohort_data(user_input)
                    break
                else:
                    print("Please enter 1")
            except ValueError:
                print("That was not a valid number please enter 1")
            except TypeError:
                print("Not a number, please enter number 1 ")

    # Retrieve data of one cohort
    def retrieve_one_cohort_data(self, cohort_id):
        cohort_repository = CohortRepository(self._connection)
        cohorts = cohort_repository.find_with_students(cohort_id)
        print(f"Cohort name: {cohorts.cohort_name}")
        print(f"Cohort start date: {cohorts.cohort_starting_date}")

        #print(cohorts.students)
        for student in cohorts.students:
            print(f"- {student.student_name}")
        

    # # Retrieve all artists
    # def retrieve_all_artists(self):
    #     artist_repository = ArtistRepository(self._connection)
    #     artists = artist_repository.all()

    #     # List them out
    #     for artist in artists:
    #         print(f"* {artist.id} - {artist.name}")
    #     print()

if __name__ == "__main__":
    app = Application()
    app.run()