# spotify-automation

A macOS Python script that automates Spotify playback — repeatedly plays a target song followed by a random song from Spotify's catalog. Useful for boosting stream counts or testing playback automation.

---

## Prerequisites

- Python 3.10+
- macOS (uses AppleScript via `osascript` to control Spotify)
- Spotify desktop app installed and logged in
- A Spotify Developer account and app (for API credentials)
- [Conda](https://docs.conda.io/en/latest/) (Miniconda or Anaconda)

---

## Setup

1. **Clone the repository**

   ```bash
   git clone <your-repo-url>
   cd spotify-automation
   ```

2. **Create a conda environment**

   ```bash
   conda create -n spotify-automation python=3.10
   ```

3. **Activate the conda environment**

   ```bash
   conda activate spotify-automation
   ```

4. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

5. **Configure environment variables**

   ```bash
   cp .env.example .env
   ```

   Then open `.env` and fill in your values (see sections below).

---

## Getting a Spotify Track URI

1. Open Spotify (desktop or web)
2. Find the song you want to target
3. Right-click the song → **Share** → **Copy Song Link**
4. The link looks like: `https://open.spotify.com/track/4uLU6hMCjMI75M1A2tKUQC`
5. Convert it to URI format: `spotify:track:4uLU6hMCjMI75M1A2tKUQC`
6. Set `TARGET_SONG_URI=spotify:track:4uLU6hMCjMI75M1A2tKUQC` in your `.env`

---

## Getting Spotify API Credentials

1. Go to [developer.spotify.com](https://developer.spotify.com) and log in
2. Click **Dashboard** → **Create App**
3. Fill in a name and description; set the redirect URI to `http://localhost` (required but unused here)
4. After creation, open your app and click **Settings**
5. Copy the **Client ID** and **Client Secret**
6. Set them in your `.env`:
   ```
   SPOTIFY_CLIENT_ID=your_client_id_here
   SPOTIFY_CLIENT_SECRET=your_client_secret_here
   ```

---

## Environment Variables

| Variable              | Description                                      | Default |
|-----------------------|--------------------------------------------------|---------|
| `SPOTIFY_CLIENT_ID`   | Your Spotify app Client ID                       | —       |
| `SPOTIFY_CLIENT_SECRET` | Your Spotify app Client Secret                 | —       |
| `TARGET_SONG_URI`     | Spotify URI of the song to play each cycle       | —       |
| `CYCLES`              | Number of cycles to run (`-1` = run forever)     | `-1`    |
| `BUFFER_SECONDS`      | Extra seconds to wait after a track finishes     | `3`     |

---

## Running

```bash
python3 src/main.py
```

Each cycle:
1. Plays your `TARGET_SONG_URI` and waits for it to finish
2. Fetches a random track from Spotify's catalog and plays it, then waits for it to finish
3. Repeats until `CYCLES` is reached (or forever if `CYCLES=-1`)

Press `Ctrl+C` to stop at any time.
