import subprocess
import time

def run_applescript(script: str) -> str:
    """Run an AppleScript command and return the output."""
    result = subprocess.run(
        ["osascript", "-e", script],
        capture_output=True, text=True
    )
    return result.stdout.strip()

def open_spotify() -> None:
    """Launch Spotify if not already open."""
    run_applescript('tell application "Spotify" to activate')
    time.sleep(3)

def play_track(uri: str) -> None:
    """Play a specific track by Spotify URI."""
    script = f'tell application "Spotify" to play track "{uri}"'
    run_applescript(script)

def get_duration() -> float:
    """Get the duration of the current track in seconds."""
    result = run_applescript('tell application "Spotify" to get duration of current track')
    try:
        return float(result) / 1000
    except ValueError:
        return 180  # Default to 3 mins if it fails

def get_player_state() -> str:
    """Get current player state: playing, paused, stopped."""
    return run_applescript('tell application "Spotify" to get player state')

def is_playing() -> bool:
    """Return True if Spotify is currently playing."""
    return get_player_state() == "playing"

def wait_for_track_to_finish(duration: float, buffer: int = 3) -> None:
    """Wait for the current track to finish playing."""
    print(f"  Waiting {duration:.0f}s for track to finish...")
    elapsed: float = 0
    interval: int = 5

    while elapsed < duration:
        time.sleep(interval)
        elapsed += interval
        if not is_playing():
            print("  Track finished or paused early.")
            break

    time.sleep(buffer)
