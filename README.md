# My Movie Database

## Purpose

This project is part of ma software engineering training.
The assignment: a command-line movie database application in Python. 
The assignment focuses on practicing:

- Persisting data in a **SQL database** using SQLAlchemy
- Structuring a project into separate modules (CLI, storage, external API)
- Consuming a **third-party REST API** (OMDB) and handling its failure modes
- Writing clean, reusable functions with proper docstrings
- Handling errors gracefully (network errors, missing data, invalid input)
- Generating a static HTML website from database records via template substitution

## Features

Accessed through a numbered menu in the terminal:

1. **List movies** – view all movies currently stored in the database
2. **Add movie** – enter a title; the app fetches the year, rating, and poster
   from the OMDB API and stores the movie automatically
3. **Delete movie** – remove a movie by title
4. **Update movie** – update a movie's rating (1.0–10.0)
5. **Stats** – average rating, median rating, and the highest/lowest rated
   movie(s) in the database
6. **Random movie** – get a random movie suggestion from the database
7. **Search movies** – search by partial title match
8. **Movies sorted by rating** – view all movies ranked highest to lowest
9. **Generate website** – build a static HTML website (`index.html`) displaying
   every movie's poster, title, and year
0. **Quit**

## Project Structure

```
MovieProjectSQLHTMLAPI/
├── main.py                    # CLI menu and application entry point
├── movie_storage_sql.py       # SQLAlchemy-based storage layer (SQLite)
├── omdb_requests.py           # Handles OMDB API requests and error handling
├── .env                       # Stores the OMDB API key (not committed to version control)
├── movies.db                  # SQLite database file (created automatically on first run)
├── _static/
│   ├── index_template.html    # HTML template with __TEMPLATE_MOVIE_GRID__ placeholder
│   ├── index.html             # Generated website (created by generate_website())
│   └── style.css              # Stylesheet for the generated website
├── requirements.txt           # Project dependencies
└── README.md
```

## Database

Movie data is stored in a local SQLite database (`movies.db`), accessed via
SQLAlchemy. The `movies` table is created automatically on first run if it
doesn't already exist:

| Column       | Type    | Notes                     |
|--------------|---------|---------------------------|
| `id`         | INTEGER | Primary key, autoincrement|
| `title`      | TEXT    | Required                  |
| `year`       | INTEGER | Required                  |
| `rating`     | REAL    | Required                  |
| `poster_url` | VARCHAR | Optional                  |

`movie_storage_sql.py` provides the storage layer: `list_movies()`,
`add_movie()`, `delete_movie()`, `update_movie()`, `search_by_title()`, and
`all_info()` (used specifically for website generation, since it also returns
`poster_url`).

## API Integration

New movies are added by title only — `omdb_requests.py` calls the
[OMDB API](https://www.omdbapi.com/) to look up the corresponding year,
rating, and poster URL, rather than requiring the user to enter them manually.

- Requires a free OMDB API key (available at https://www.omdbapi.com/apikey.aspx)
- The API key is stored in a `.env` file and loaded using `python-dotenv`
- Network errors, timeouts, HTTP errors, and "movie not found" responses are
  all handled explicitly, so a failed lookup informs the user instead of
  crashing the app

### Setting up the API key

Create a `.env` file in the project root with the following content:

```
OMDB_API_KEY=your_api_key_here
```

## How Website Generation Works

The `generate_website()` function:

1. Loads all movies (including poster URLs) via `movie_storage_sql.all_info()`
2. Builds an HTML string for each movie (poster image, title, year)
3. Reads `_static/index_template.html`
4. Replaces the `__TEMPLATE_MOVIE_GRID__` placeholder with the generated movie HTML
5. Writes the result to `_static/index.html`
6. Reports success (including the number of movies) to the user

## Requirements

- Python 3.x
- `colorama` (colored terminal output)
- `requests` (calling the OMDB API)
- `python-dotenv` (loading the API key from `.env`)
- `sqlalchemy` (database access)

Install dependencies with:

```bash
pip install -r requirements.txt
```

## Usage

Run the application from the command line:

```bash
python main.py
```

Follow the on-screen menu to manage movies and generate the website. Once
generated, open `_static/index.html` in a browser to view the result.
