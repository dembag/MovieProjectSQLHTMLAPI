import os
from urllib import response
import requests
from dotenv import load_dotenv
import colorama
from colorama import Fore
colorama.init(autoreset=True)

# API key path
basedir = os.path.abspath(os.path.dirname(__file__))
load_dotenv(os.path.join(basedir, ".env"))
OMDB_API_KEY = os.getenv("OMDB_API_KEY")


def fetch_movie_from_OMDB(title):
    """ Gets the movie information from OMDB API by title."""
    url = "http://www.omdbapi.com/"
    params = {
        "apikey": OMDB_API_KEY,
        "t": title
    }

    try:
        response = requests.get(url, params=params, timeout=5)
        response.raise_for_status() # raises HTTPError
    except requests.exceptions.ConnectionError:
        print(Fore.RED + "Could not connect to the OMDB API. Check your internet connection.")
        return None
    except requests.exceptions.Timeout:
        print(Fore.RED + "The request timed out. Please try again.")
        return None
    except requests.exceptions.HTTPError as e:
        print(Fore.RED + f"API returned an error: {e}")
        return None
    except requests.exceptions.RequestException as e:
        print(Fore.RED + f"Request failed: {e}")
        return None

    movie_data = response.json()

    if movie_data.get("Response") == "False":
        return None

    return movie_data