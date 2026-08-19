import sys
import random
from statistics import median
import colorama
from colorama import Fore
import movie_storage_sql as storage
import omdb_requests as omdb
colorama.init(autoreset=True)



def main_menu():
    """ Displays the main menu and gets the user input"""
    print(Fore.LIGHTBLUE_EX + "\nMenu:")
    print(Fore.GREEN + "1. List movies\n"
          "2. Add movie\n"
          "3. Delete movie\n"
          "4. Update movie\n"
          "5. Stats\n"
          "6. Random movie\n"
          "7. Search movies\n"
          "8. Movies sorted by rating\n"
          "9. Generate website\n\n"
          "0. Quit")

    while True:
        try:
            choice = int(input(Fore.LIGHTBLUE_EX + "Enter choice (0-9): "))
            if choice not in range(0, 10):
                raise ValueError
            return choice
        except ValueError:
            print(Fore.RED + "Choice needs to be a digit (0-9).")


def enter_to_continue():
    """ Asks the user to press enter to continue """
    input(Fore.LIGHTBLUE_EX + "\nPress Enter to continue.")


def list_movies():
    """ Displays the total number of movies in the database
        and displays all the movies in the list."""
    movies = storage.list_movies()
    if not movies:
        print(Fore.RED + "Database is empty.")
        enter_to_continue()
        return

    number_of_movies = len(movies)

    print(Fore.LIGHTBLUE_EX + "\nThere are " + Fore.GREEN + f"{number_of_movies} "
        + Fore.LIGHTBLUE_EX + "movies in My Movie Database.")

    for movie in movies:
        print(Fore.GREEN + f'- {movie["title"]} ({movie["year"]}), {movie["rating"]}')

    enter_to_continue()


def add_new_movie():
    """ Gets a new movie title and rating
        and adds them to the database. """
    movies = storage.list_movies()
    print(movies)

    # User input new_movie_title
    while True:
        while True:
            new_movie_title = input(Fore.LIGHTBLUE_EX + "\nEnter new movie title: ").lower().strip()
            if not new_movie_title:
                print(Fore.RED + "No title entered.")
                continue
            for movie in movies:
                if new_movie_title == movie.get("title").lower():
                    print(Fore.RED + f"{new_movie_title} already exists.")
                    enter_to_continue()
                    return
            break

        new_movie_data = omdb.fetch_movie_from_OMDB(new_movie_title)
        print(new_movie_data)

        if new_movie_data is None:
            print(f"{new_movie_title} not found.")
        else:
            # Format required data for database
            title = new_movie_data.get("Title")
            year = new_movie_data.get("Year")
            rating = new_movie_data.get("imdbRating")
            rating = float(rating) if rating and rating != "N/A" else None
            poster_url = new_movie_data.get("Poster")
            poster_url = poster_url if poster_url and poster_url != "N/A" else None

            # Add record to table
            result = storage.add_movie(title, year, rating, poster_url)

            if result is None:
                print(Fore.RED + "Failed to add movie to database.")
            else:
                print(Fore.YELLOW + f"{title}" + Fore.GREEN + " successfully added.")

        enter_to_continue()
        break


def delete_movie():
    """Asks for a movie title to delete from the list
        informs user if it doesn't exist or if it is successfully deleted"""
    movies = storage.list_movies()
    if not movies:
        print(Fore.RED + "Database is empty.")
        enter_to_continue()
        return

    match = None
    while True:
        title_to_delete = input(Fore.LIGHTBLUE_EX + "\nEnter movie title to delete: ").lower().strip()
        if not title_to_delete:
            print(Fore.RED + "No title entered.")
            continue
        for movie in movies:
            if title_to_delete == movie.get("title").lower():
                match = movie.get("title")
                break
        break

    if match:
        storage.delete_movie(match)
        print(Fore.YELLOW + f"{match}" + Fore.GREEN + " successfully deleted.")
    else:
        print(Fore.RED + f"{title_to_delete} isn't in database.")

    enter_to_continue()


def update_movie():
    """ Allows the user to update the rating for a movie
        informs the user if it doesn't exist or is successfully updated"""
    movies = storage.list_movies()
    if not movies:
        print(Fore.RED + "Database is empty.")
        enter_to_continue()
        return

    while True:
        title_to_update = input(Fore.LIGHTBLUE_EX + "\nEnter movie to update: ").lower().strip()
        if not title_to_update:
            print(Fore.RED + "No title entered.")
            continue
        break

    match = None
    for movie in movies:
        if title_to_update == movie.get("title").lower():
            match = movie.get("title")
            break

    if match:
        updated_movie_rating = 0.0
        while True:
            try:
                updated_movie_rating = float(input(Fore.LIGHTBLUE_EX +
                                               "Enter movie rating (1.0-10.0): "))
                if not 1.0 <= updated_movie_rating <= 10.0:
                    print(Fore.RED +
                          f"{updated_movie_rating} is outside the valid range. ")
                    continue
            except ValueError:
                print(Fore.RED + "Rating must be numerical.")
                continue
            break

        updated = storage.update_movie(match, updated_movie_rating)
        if updated:
            print(Fore.YELLOW + f"{match}" + Fore.GREEN + " successfully updated.")
        else:
            print(Fore.RED + f"Failed to update {match}.")
    else:
        print(Fore.RED + f"{title_to_update} is not in database.")

    enter_to_continue()


def stats():
    """ Displays Average rating, Median rating, Best movie, Worst movie """
    # Display the average movie rating
    movies = storage.list_movies()
    if not movies:
        print(Fore.RED + "Database is empty.")
        enter_to_continue()
        return

    ratings_sum = 0
    ratings_list = []
    for movie in movies:
        rating = movie["rating"]
        ratings_sum += rating
        ratings_list.append(rating)

    average_rating = ratings_sum / len(movies)
    print(Fore.LIGHTBLUE_EX + "\nStats\n-----\nAverage rating: " +
    Fore.GREEN + f"{round(average_rating,2)}")

    # Display the median rating
    median_rating = median(ratings_list)
    print(Fore.LIGHTBLUE_EX + "Median rating:  " + Fore.GREEN + f"{round(median_rating,2)}")

    # Display highest rated movie/s
    print(Fore.LIGHTBLUE_EX + "Highest rated:  ", end="")
    highest_rating = max(ratings_list)
    count = 0
    for movie in movies:
        title = movie["title"]
        year = movie["year"]
        rating = movie["rating"]
        if movie["rating"] == highest_rating:
            count += 1
            if count == 1:
                print(Fore.YELLOW + f'{title} ({year}), {rating}')
            if count > 1:
                print(Fore.YELLOW + (" " * 16) +
                f'{title} ({year}), {rating}')

    # Display lowest rated movie/s
    print(Fore.LIGHTBLUE_EX + "Lowest rated:   ", end="")
    lowest_rating = min(ratings_list)
    count = 0
    for movie in movies:
        title = movie["title"]
        year = movie["year"]
        rating = movie["rating"]
        if rating == lowest_rating:
            count += 1
            if count == 1:
                print(Fore.RED + f'{title} ({year}), {rating}')
            if count > 1:
                print(Fore.RED +
                f'{" " * 16}{title} ({year}), {rating}')

    enter_to_continue()


def random_movie():
    """ Displays a randomly selected movie and the rating """
    movies = storage.list_movies()
    print(movies)
    if not movies:
        print(Fore.RED + "Database is empty.")
        enter_to_continue()
        return

    random_movie = random.choice(movies)
    print(Fore.LIGHTBLUE_EX + "\nYour movie for tonight: " +
          Fore.GREEN + f"{random_movie['title']} ({random_movie['year']}), "
                       f"it's rated {random_movie['rating']}")

    enter_to_continue()


def search_movies():
    """ Allows the user to search the database for a movie. """
    movies = storage.list_movies()
    if not movies:
        print(Fore.RED + "Database is empty.")
        enter_to_continue()
        return

    while True:
        search_string = input(Fore.LIGHTBLUE_EX + "\nEnter part of movie title: ").lower().strip()
        if not search_string:
            print(Fore.RED + "No characters entered.")
            continue
        break

    results = storage.search_by_title(search_string)
    if results:
        for movie in results:
            title = movie["title"]
            year = movie["year"]
            rating = movie["rating"]
            print(Fore.GREEN + f'- {title} ({year}), {rating}')
    else:
        print(Fore.RED + "No matches found.")

    enter_to_continue()


def sort_by_rating():
    """ Displays all movies sorted by rating."""
    movies = storage.list_movies()
    if not movies:
        print(Fore.RED + "Database is empty.")
        enter_to_continue()
        return

    print(Fore.LIGHTBLUE_EX + "\nSorted by rating:")

    sorted_movies = sorted(movies, key=lambda movie: movie["rating"],
                           reverse=True)

    highest_rating = sorted_movies[0]["rating"]
    lowest_rating = sorted_movies[-1]["rating"]

    for movie in sorted_movies:
        title = movie["title"]
        rating = movie["rating"]
        year = movie["year"]

        if rating == highest_rating:
            print(Fore.YELLOW + f"- {title} ({year}), {rating}")
        elif rating == lowest_rating:
            print(Fore.RED + f"- {title} ({year}), {rating}")
        else:
            print(Fore.GREEN + f"- {title} ({year}), {rating}")

    enter_to_continue()


def generate_website():
    """ Generates a block of HTML to insert into the index_template.html
        that will display the title year and poster of each movie in the
        database.
    """
    movies = storage.all_info()
    if not movies:
        print(Fore.RED + "Database is empty.")
        enter_to_continue()
        return

    # Create HTML string
    output = ""
    for movie in movies:
        title = movie.get('title', 'Unknown Title')
        year = movie.get('year', 'Unknown')
        poster = movie.get('poster_url', '')

        html_string = "<li><div class='movie'>"
        html_string += (f"<img class='movie-poster' src='{ poster }' "
                        f"title='{ title }'>")
        html_string += f"<div class='movie-title'>{ title }</div>"
        html_string += f"<div class='movie-year'>{ year }</div>"
        html_string += "</div></li>"

        output += html_string

    # Load template
    with open("_static/index_template.html", "r", encoding="utf-8") as file:
        template = file.read()

    # Add movie blocks
    template = template.replace("__TEMPLATE_MOVIE_GRID__", output)

    # Save as index.html
    with open("_static/index.html", "w", encoding="utf-8") as f:
        f.write(template)

    print(Fore.GREEN + f"Website was generated successfully with {len(movies)} movies.")

    enter_to_continue()


def main():
    """ Dictionary to store the movies and the rating. """

    function_list = [
        quit,
        list_movies,
        add_new_movie,
        delete_movie,
        update_movie,
        stats,
        random_movie,
        search_movies,
        sort_by_rating,
        generate_website
    ]
    command_choice = -1


    # Display title when app starts
    print(Fore.LIGHTBLUE_EX + f'\n{"*" * 8} My Movie Database {"*" * 8}')

    while command_choice != 0:
        command_choice = main_menu()
        if command_choice != 0:
            function_list[command_choice]()
        else:
            print(Fore.CYAN + "\nThanks for using My Movie Database.")
            print(Fore.CYAN + "Bye!")
            sys.exit()

if __name__ == "__main__":
    main()
