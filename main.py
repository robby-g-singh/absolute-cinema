import os
import requests
from dotenv import load_dotenv
from datetime import date, timedelta

# Load from .env into environment
load_dotenv()
tmdb_api_key = os.getenv("TMDB_API_KEY")

# experimenting with timestamps to retrieve 90 days worth of film data from TMDB API
today = date.today()
end_date = today + timedelta(days=90)

tmdb_url = 'https://api.themoviedb.org/3/discover/movie'
page = 1
data = []

with requests.Session() as session:
    session.headers.update({
        "Authorization": f"Bearer {tmdb_api_key}",
        "Accept": "application/json"
    })
    session.params = {
        "include_adult": False,
        "include_video": False,
        "language": "en-US",
        "region": "US",
        "release_date.gte": today.isoformat(),
        "release_date.lte": end_date.isoformat(),
        "with_release_type": "2|3",
        "sort_by": "primary_release_date.desc"
    }

    while True:
        response = session.get(tmdb_url, params={"page": page})
        response.raise_for_status()
        items = response.json().get("results", [])
        data.extend(items)

        if not items:
            break

        page += 1
