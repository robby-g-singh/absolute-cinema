import os
from dotenv import load_dotenv
import requests

# Load from .env into environment
load_dotenv()
tmdb_api_key = os.getenv("TMDB_API_KEY")

tmdb_url = ('https://api.themoviedb.org/3/discover/movie?include_adult=false&include_video=false&language=en-US&page=1'
            '&sort_by=popularity.desc')
headers = {
    "Authorization": f"Bearer {tmdb_api_key}",
    "Accept": "application/json"
}

response = requests.get(tmdb_url, headers=headers)

print(response.json())