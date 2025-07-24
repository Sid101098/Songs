# 🎧 Audio Fetcher Tool (with Flask)

A lightweight Flask-based web utility that helps fetch audio streams from publicly accessible online sources based on either:

- Search keywords
- Direct content links

This tool was designed for convenience, experimentation, and personal productivity use.

---

## ✨ Features

- Simple web interface (paste multiple lines)
- Accepts **either search terms or direct content URLs**
- Extracts and processes the **best available audio stream**
- Output format: `.mp3` (default)
- Files are stored locally in a `/downloads/` directory

---

## 🚀 Quickstart

### 1. Clone the repo

```bash
git clone https://github.com/YOUR-USERNAME/audio-fetcher.git
cd audio-fetcher

Set up your environment

python3 -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
RUN
brew install ffmpeg 
RUN
python app.py
