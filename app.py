"""
YouTube Downloader Web App
Flask backend that wraps yt_dlp for browser-based video/audio downloading.
"""

import os
import re
import shutil
import tempfile
import glob
from flask import Flask, render_template, request, send_file, jsonify
import yt_dlp

app = Flask(__name__)


def sanitize_filename(filename):
    """Sanitizes filename by replacing unsafe characters with underscores."""
    return re.sub(r'[^\w\-_\. ]', '_', filename)


@app.route('/')
def index():
    """Serve the main page."""
    return render_template('index.html')


@app.route('/download', methods=['POST'])
def download():
    """
    Download a YouTube video/audio and send it to the browser.
    Expects JSON: { "url": "...", "format": "audio"|"video"|"both" }
    """
    data = request.get_json()
    if not data or 'url' not in data:
        return jsonify({'error': 'No URL provided'}), 400

    url = data['url'].strip()
    fmt = data.get('format', 'both').strip()

    if not url:
        return jsonify({'error': 'URL cannot be empty'}), 400

    # Create a temporary directory for the download
    tmp_dir = tempfile.mkdtemp()

    try:
        ydl_opts = {
            'outtmpl': os.path.join(tmp_dir, '%(title)s.%(ext)s'),
            'ignoreerrors': False,
            'noplaylist': True,  # Only download single video for web UI
            'quiet': True,
            'no_warnings': True,
        }

        if fmt == 'audio':
            ydl_opts['format'] = 'bestaudio/best'
            ydl_opts['postprocessors'] = [{
                'key': 'FFmpegExtractAudio',
                'preferredcodec': 'mp3',
                'preferredquality': '192',
            }]
        elif fmt == 'video':
            ydl_opts['format'] = 'bestvideo[ext=mp4]/bestvideo'
        else:  # both
            ydl_opts['format'] = 'bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best'

        # Download the video
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=True)

        if info is None:
            return jsonify({'error': 'Could not retrieve video information. Check the URL.'}), 400

        # Find the downloaded file
        files = glob.glob(os.path.join(tmp_dir, '*'))
        if not files:
            return jsonify({'error': 'Download failed — no file was produced.'}), 500

        # Get the most recently modified file (in case of post-processing)
        downloaded_file = max(files, key=os.path.getmtime)
        filename = os.path.basename(downloaded_file)

        return send_file(
            downloaded_file,
            as_attachment=True,
            download_name=filename,
        )

    except yt_dlp.utils.DownloadError as e:
        error_msg = str(e)
        # Clean up common yt_dlp error prefixes
        if 'ERROR:' in error_msg:
            error_msg = error_msg.split('ERROR:')[-1].strip()
        return jsonify({'error': f'Download failed: {error_msg}'}), 400

    except Exception as e:
        return jsonify({'error': f'An unexpected error occurred: {str(e)}'}), 500

    finally:
        # Clean up temp directory after a short delay
        # Note: send_file reads the file first, so cleanup in finally is safe
        # for non-streaming responses. For large files, consider a cleanup task.
        try:
            shutil.rmtree(tmp_dir, ignore_errors=True)
        except Exception:
            pass


if __name__ == '__main__':
    app.run(debug=True, port=5000)
