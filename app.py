from flask import Flask, render_template, request, send_from_directory
import yt_dlp
import os
import re

app = Flask(__name__)
DOWNLOAD_FOLDER = "downloads"
os.makedirs(DOWNLOAD_FOLDER, exist_ok=True)

YOUTUBE_REGEX = re.compile(r'(https?://)?(www\.)?(youtube\.com|youtu\.be)/.+')

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        input_lines = request.form.get("songs", "").strip().split("\n")
        downloaded_files = []

        for line in input_lines:
            query = line.strip()
            if not query:
                continue

            # Detect if it's a YouTube link or search term
            if YOUTUBE_REGEX.match(query):
                input_type = query
            else:
                input_type = f"ytsearch1:{query}"

            try:
                ydl_opts = {
                    'format': 'bestaudio/best',
                    'outtmpl': os.path.join(DOWNLOAD_FOLDER, '%(title)s.%(ext)s'),
                    'noplaylist': True,
                    'quiet': True,
                    'postprocessors': [{
                        'key': 'FFmpegExtractAudio',
                        'preferredcodec': 'mp3',
                        'preferredquality': '192',
                    }],
                }
                with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                    info = ydl.extract_info(input_type, download=True)
                    title = ydl.prepare_filename(info).rsplit('.', 1)[0] + ".mp3"
                    downloaded_files.append(os.path.basename(title))
            except Exception as e:
                downloaded_files.append(f"Error: {query} - {e}")

        return render_template("index.html", files=downloaded_files)

    return render_template("index.html", files=None)

@app.route("/downloads/<filename>")
def download_file(filename):
    return send_from_directory(DOWNLOAD_FOLDER, filename, as_attachment=True)

if __name__ == "__main__":
    app.run(debug=True)
