
# 🎥 YouTube Video & Playlist Downloader 🎥

**A versatile tool to download YouTube videos and playlists with ease — now with a sleek web interface!**

## By [Adebowale](https://github.com/Adebowale-hub)

---

## 📜 Table of Contents
- [✨ Features](#-features)
- [⚙️ Installation](#%EF%B8%8F-installation)
- [🚀 Usage](#-usage)
- [🌐 Web App](#-web-app)
- [🤝 Contributions](#-contributions)

---

## ✨ Features
- 📥 **Download Single Video**: Easily download individual YouTube videos.
- 🎵 **Audio Only**: Extract and download audio from YouTube videos as MP3.
- 📺 **Download Playlists**: Download entire playlists with a single command.
- 🌐 **Web Interface**: Modern, dark-themed browser UI powered by Flask.
- 📁 **Custom Download Location**: Choose where to save your files (CLI mode).
- 🌈 **Colorful Terminal Output**: Enhanced terminal experience with colored text.
- 📊 **Progress Tracking**: Real-time download progress monitoring.

---

## ⚙️ Installation

Before you start, ensure you have Python installed on your system. You can download it from [python.org](https://www.python.org/downloads/).

1. **Clone the Repository**
    ```sh
    git clone https://github.com/Adebowale-hub/YouTube-Video-And-Playlist-Downloader.git
    cd YouTube-Video-And-Playlist-Downloader
    ```

2. **Install Required Packages**
    ```sh
    pip install -r requirements.txt
    ```

### Required Python Packages:
- `yt-dlp`
- `flask`
- `colorama`
- `alive-progress`

---

## 🚀 Usage

### CLI Mode

Run the script directly in your terminal:
```sh
python youtube_downloader.py
```

Follow the prompts to:
- **Select Option**: Choose `1` for single video or `2` for playlist.
- **Enter URL**: Provide the video or playlist URL.
- **Download Location**: Specify the download folder.
- **Select Download Type**: Choose from audio only, video only, or both.

---

## 🌐 Web App

Launch the web interface:
```sh
python app.py
```

Then open **http://127.0.0.1:5000** in your browser.

The web UI lets you:
1. Paste a YouTube URL
2. Pick a format (Audio / Video / Both)
3. Click Download — the file saves straight to your browser

---

## 🤝 Contributions

Feel free to contribute! Check out the repository and create a pull request or open an issue with suggestions.

🔗 **GitHub Repository**: [YouTube Video & Playlist Downloader](https://github.com/Adebowale-hub/YouTube-Video-And-Playlist-Downloader)

---

**Developed with ❤️ by [Adebowale](https://github.com/Adebowale-hub)**