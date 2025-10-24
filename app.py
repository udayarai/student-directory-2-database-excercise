from lib.database_connection import DatabaseConnection
import os

class Application():
    def __init__(self):
        # Connect to the database
        self._connection = DatabaseConnection()
        self._connection.connect()

        # Seed with some seed data
        self._connection.seed("seeds/student_directory.sql")

    def run(self):
        pass
    #     os.system("clear")
    #     print("Welcome to the music library manager!\n")

    #     print("1 - List all albums")
    #     print("2 - List all artists\n")

    #     while True:
    #         try:
    #             user_input = int(input("Enter your choice: "))
    #             if user_input == 1:
    #                 print("\nHere is the list of albums:")
    #                 return self.retrieve_all_albums()
    #             elif user_input == 2:
    #                 print("\nHere is the list of artists:")
    #                 return self.retrieve_all_artists()
    #             else:
    #                 print("Please enter 1 or 2")
    #         except ValueError:
    #             print("That was not a valid number please enter 1 or 2 ")
    #         except TypeError:
    #             print("Not a number, please enter number 1 or 2 ")


    # # Retrieve all artists
    # def retrieve_all_artists(self):
    #     artist_repository = ArtistRepository(self._connection)
    #     artists = artist_repository.all()

    #     # List them out
    #     for artist in artists:
    #         print(f"* {artist.id} - {artist.name}")
    #     print()

    # # Retrieve all albums
    # def retrieve_all_albums(self):
    #     album_repository = AlbumRepository(self._connection)
    #     albums = album_repository.all()

    #     #List album out
    #     for album in albums:
    #         print(f"* {album.id} - {album.title}")
    #     print()

if __name__ == "__main__":
    app = Application()
    app.run()