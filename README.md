# YouTube Downloader

A simple command-line tool to download YouTube videos, audio, and playlists using [pytubefix](https://github.com/JuanBindez/pytubefix).

## Features

- Download videos at custom resolutions (1080p, 720p, 480p, 360p)
- Download audio-only (MP3)
- Download entire playlists at highest resolution
- Real-time download progress display

## Requirements

- Python 3.10+
- `pytubefix`

## Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/YOUR_USERNAME/yt-downloader.git
   cd yt-downloader
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

## Usage

```bash
python main.py
```

You'll be prompted to:
1. Choose download type: **Video**, **Audio**, or **Playlist**
2. Enter the YouTube URL
3. Select resolution (for video downloads)

## Example

```
Enter what you want to download 1.video  2.audio  3.playlist
Enter choice: 1
Enter url: https://www.youtube.com/watch?v=...
Enter your Choice of Video resolution :
1.1080p  2.720p  3.480p  4.360p
Enter resolution: 2
```

## Notes

- Downloaded files are saved in the current working directory.
- Playlist downloads always use the highest available resolution.
- Some resolutions may not be available for all videos.

## License

This project is licensed under the MIT License. See [LICENSE](LICENSE) for details.
