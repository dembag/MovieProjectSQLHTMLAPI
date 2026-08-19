
from sqlalchemy import create_engine, text




# Database url
DB_URL = "sqlite:///movies.db"

# Create the engine
engine = create_engine(DB_URL, echo=True)

# Create movies table
with engine.connect() as connection:
    connection.execute(text("""
        CREATE TABLE IF NOT EXISTS movies (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            year INTEGER NOT NULL,
            rating REAL NOT NULL,
            poster_url VARCHAR(500)
        )
    """))
    connection.commit()


def list_movies():
    """ Get all movies from the database."""
    with engine.connect() as connection:
        result = connection.execute(text("SELECT title, year, rating FROM movies"))
        movies = result.fetchall()
        movies_list = []
        for movie in movies:
            title, year, rating = movie
            movies_list.append({"title": title, "year": year, "rating": rating})

        return movies_list


def add_movie(title, year, rating, poster_url):
    """Add a new movie to the database."""
    result = None
    with engine.connect() as connection:
        try:
            result = connection.execute(text("INSERT INTO movies (title, year, rating, poster_url) VALUES "
                                    "(:title, :year, :rating, :poster_url)"),
                               {"title": title, "year": year, "rating": rating, "poster_url": poster_url})
            connection.commit()
        except Exception as e:
            print(f"Error: {e}")
        return result


def delete_movie(title):
    """Delete a movie from the database."""
    with engine.connect() as connection:
        try:
            result = connection.execute(
                        text("DELETE FROM movies WHERE title= :title"),
                 {"title": title}
            )
            connection.commit()
            if result.rowcount == 0:
                print(f"'{title}' not found.")
        except Exception as e:
            print(f"Error: {e}")


def update_movie(title, rating):
    """Update a movie's rating in the database."""
    with engine.connect() as connection:
        try:
            result = connection.execute(
                text("UPDATE movies SET rating = :rating WHERE title= :title"),
                {"rating": rating, "title": title})
            connection.commit()
            if result.rowcount == 0:
                return False
            else:
                return True
        except Exception as e:
            print(f"Error: {e}")
            return False


def search_by_title(search_string):
    """ Get all movies from the database."""
    with engine.connect() as connection:
        result = connection.execute(text("SELECT title, year, rating FROM movies "
                                         "WHERE title LIKE LOWER(:search_string)"),
                                    {"search_string": f"%{search_string}%"}
                                    )
        movies = result.fetchall()
        movies_list = []
        for movie in movies:
            title, year, rating = movie
            movies_list.append({"title": title, "year": year, "rating": rating})

        return movies_list


def all_info():
    """ Get all information from movies database for website generation."""
    with engine.connect() as connection:
        result = connection.execute(text("SELECT title, year, rating, poster_url FROM movies"))
        movies = result.fetchall()
        movies_list = []
        for movie in movies:
            title, year, rating, poster_url = movie
            movies_list.append({"title": title, "year": year, "rating": rating,
                                "poster_url": poster_url})

        return movies_list