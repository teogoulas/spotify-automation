import time
import os
from dotenv import load_dotenv
from player import play_track, open_spotify, get_duration, wait_for_track_to_finish
from spotify_api import get_random_song_uri

load_dotenv()

CLIENT_ID     = os.getenv("SPOTIFY_CLIENT_ID")
CLIENT_SECRET = os.getenv("SPOTIFY_CLIENT_SECRET")
TARGET_SONG   = os.getenv("TARGET_SONG_URI")
CYCLES        = int(os.getenv("CYCLES", -1))
BUFFER        = int(os.getenv("BUFFER_SECONDS", 3))

def main() -> None:
    print("Starting Spotify automation...")
    open_spotify()

    cycle = 0
    while CYCLES == -1 or cycle < CYCLES:
        cycle += 1
        print(f"\n── Cycle {cycle} ──")

        # Step 1: Play the target song
        print("  Playing target song...")
        play_track(TARGET_SONG)
        time.sleep(2)
        duration = get_duration()
        wait_for_track_to_finish(duration, BUFFER)

        # Step 2: Fetch and play a real random song
        print("  Fetching a random song from Spotify...")
        random_uri = get_random_song_uri(CLIENT_ID, CLIENT_SECRET)
        play_track(random_uri)
        time.sleep(2)
        duration = get_duration()
        wait_for_track_to_finish(duration, BUFFER)

    print("\nDone! All cycles completed.")

if __name__ == "__main__":
    main()
