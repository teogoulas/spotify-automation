import time
import random
import base64
import requests

_token_cache: dict = {"token": None, "expires_at": 0}

def get_spotify_token(client_id: str, client_secret: str) -> str:
    """Get a Spotify access token using Client Credentials flow (no user login needed)."""
    now = time.time()
    if _token_cache["token"] and now < _token_cache["expires_at"]:
        return _token_cache["token"]

    credentials = f"{client_id}:{client_secret}"
    encoded = base64.b64encode(credentials.encode()).decode()

    response = requests.post(
        "https://accounts.spotify.com/api/token",
        headers={"Authorization": f"Basic {encoded}"},
        data={"grant_type": "client_credentials"}
    )
    data = response.json()
    _token_cache["token"] = data["access_token"]
    _token_cache["expires_at"] = now + data["expires_in"] - 60
    return _token_cache["token"]

def get_random_song_uri(client_id: str, client_secret: str) -> str:
    """Fetch a genuinely random song URI from Spotify's catalog."""
    token = get_spotify_token(client_id, client_secret)

    search_chars = "abcdefghijklmnopqrstuvwxyz0123456789"
    query_char   = random.choice(search_chars)
    offset       = random.randint(0, 1000)

    response = requests.get(
        "https://api.spotify.com/v1/search",
        headers={"Authorization": f"Bearer {token}"},
        params={
            "q": query_char,
            "type": "track",
            "limit": 10,
            "offset": offset
        }
    )

    data = response.json()
    tracks = data.get("tracks", {}).get("items", [])

    if not tracks:
        print("  No tracks found, retrying...")
        return get_random_song_uri(client_id, client_secret)

    track  = random.choice(tracks)
    uri    = track["uri"]
    name   = track["name"]
    artist = track["artists"][0]["name"]
    print(f"  Random song: {name} by {artist}")
    return uri
