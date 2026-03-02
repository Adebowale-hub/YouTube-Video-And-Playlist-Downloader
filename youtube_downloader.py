"""
Hi, I'm Divyanshu. You can check out my GitHub profile at divyanshupatel17. 
I'm seeking help to further develop my YouTube video and playlist downloader script. 
Any suggestions or contributions would be greatly appreciated!
LOVE!
"""
import os
import re
import time
import yt_dlp
from colorama import Fore, Style, init

# Initialize colorama for colorful terminal output
init(autoreset=True)

def sanitize_filename(filename):
    """
    Sanitizes the filename by replacing any characters that are not alphanumeric or common symbols
    with underscores.
    """
    return re.sub(r'[^\w\-_\. ]', '_', filename)

def progress_hook(d):
    """
    Hook to monitor download progress
    """
    if d['status'] == 'downloading':
        try:
            p = d.get('_percent_str', 'N/A').replace('%','')
            print(f"{Fore.GREEN}Downloading: {d.get('_percent_str', 'N/A')} of {d.get('_total_bytes_str', 'Unknown size')} at {d.get('_speed_str', 'Unknown speed')}", end='\r')
        except:
             pass
    if d['status'] == 'finished':
        print(f"\n{Fore.CYAN}Download Success: {d['filename']}")

def download(url, download_location, is_playlist=False, audio_only=False, video_only=False):
    """
    Downloads video/playlist using yt-dlp
    """
    
    if not os.path.exists(download_location):
        os.mkdir(download_location)

    ydl_opts = {
        'outtmpl': os.path.join(download_location, '%(title)s.%(ext)s'),
        'progress_hooks': [progress_hook],
        'ignoreerrors': True, # Skip unavailable videos in playlist
        'format': 'best', # Default to best
    }

    if audio_only:
         ydl_opts['format'] = 'bestaudio/best'
         ydl_opts['postprocessors'] = [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '192',
        }]
    elif video_only:
        ydl_opts['format'] = 'bestvideo'
    else:
        ydl_opts['format'] = 'bestvideo+bestaudio/best'

    
    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            # For playlists, yt-dlp handles it automatically if the URL is a playlist
            ydl.download([url])
            
    except Exception as e:
        print(f"{Fore.RED}Error: {e}")

if __name__ == "__main__":
    # Main script execution starts here
    print(f"{Fore.YELLOW}YouTube Downloader (Powered by yt-dlp)")
    option = input(f"{Fore.YELLOW}Select an option: 1 for video, 2 for playlist: ").strip()
    
    url = input(f"{Fore.YELLOW}Enter the url: ").strip()
    download_location = input(f"{Fore.YELLOW}Enter the download location: ").strip()
    
    # Display and select download type
    download_types = ["1 for audio only", "2 for video only", "3 for both audio and video"]
    for download_type in download_types:
        print(download_type)
    
    try:
        dt_choice = int(input(f"{Fore.YELLOW}Select download type: ").strip())
    except ValueError:
        dt_choice = 3 # Default to both
    
    audio_only = (dt_choice == 1)
    video_only = (dt_choice == 2)
    
    # Run download
    download(url, download_location, is_playlist=(option=='2'), audio_only=audio_only, video_only=video_only)
    
    print(f"{Fore.MAGENTA}Task Completed!")
