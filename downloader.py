import os
import yt_dlp
import uuid

def download_video(url, output_dir):
    """
    Downloads a YouTube video and extracts audio in MP3 format.
    Returns the path to the downloaded file.
    """
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
        
    file_id = str(uuid.uuid4())
    output_template = os.path.join(output_dir, f'%(title)s_{file_id}.%(ext)s')
    
    ydl_opts = {
        'format': 'bestaudio/best',
        'outtmpl': output_template,
        'writethumbnail': True,
        'postprocessors': [
            {
                'key': 'FFmpegExtractAudio',
                'preferredcodec': 'mp3',
                'preferredquality': '192',
            },
            {
                'key': 'EmbedThumbnail',
            }
        ],
        'noplaylist': True,
        'quiet': True,
        'no_warnings': True,
    }
    
    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=True)
            # Find the final filename
            filename = ydl.prepare_filename(info)
            
            # yt-dlp's FFmpegExtractAudio postprocessor changes the extension to .mp3
            base, ext = os.path.splitext(filename)
            if os.path.exists(base + '.mp3'):
                filename = base + '.mp3'
                
            return filename
    except Exception as e:
        print(f"Error downloading: {e}")
        return None
