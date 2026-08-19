import json

def get_movies():
    """
    Returns a dictionary of movies in the format:
    {movie title:{release_year: year, "rating: rating (0.0 to 10.0)}}
    :return: movies_dict
    """
    try:
        with open("movies.json", "r", encoding="utf-8") as file:
            return json.load(file)

    except FileNotFoundError:
        print("Movie database not found. Starting with an empty database.")
        return {}

    except json.JSONDecodeError:
        print("Movie database is corrupted.")
        return {}


def save_movies(movies):
    """
    Gets all your movies as an argument and saves them to the JSON file.
    """
    try:
        with open("movies.json", "w", encoding="utf-8") as file:
            json.dump(movies, file)
    except TypeError:
        print("Error: Movie data contains values that cannot be saved.")
    except OSError as error:
        print(f"Error: Could not save movies. {error}")


def add_movie(title, year, rating):
    """
    Adds a movie to the movies database.
    Loads the information from the JSON file, add the movie,
    and saves it. The function doesn't need to validate the input.
    """
    movies = get_movies()
    movies.update({title:{"release_year": year, "rating": rating}})
    save_movies(movies)


def delete_movie(title):
    """
    Deletes a movie from the movies database.
    Loads the information from the JSON file, deletes the movie,
    and saves it. The function doesn't need to validate the input.
    """
    movies = get_movies()
    movies.pop(title)
    save_movies(movies)


def update_movie(title, rating):
    """
    Updates a movie from the movies database.
    Loads the information from the JSON file, updates the movie,
    and saves it. The function doesn't need to validate the input.
    """
    movies = get_movies()
    movies[title]["rating"] = rating
    save_movies(movies)
