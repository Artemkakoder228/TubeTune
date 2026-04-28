import os
import yt_dlp
import uuid

def download_video(url, output_dir):
    """
    Downloads a YouTube video in MP4 format (best video + best audio).
    Returns the path to the downloaded file.
    """
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
        
    file_id = str(uuid.uuid4())
    output_template = os.path.join(output_dir, f'%(title)s_{file_id}.%(ext)s')
    
    ydl_opts = {
        'format': 'bestvideo+bestaudio/best',
        'outtmpl': output_template,
        'merge_output_format': 'mp4',
        'noplaylist': True,
        'quiet': True,
        'no_warnings': True,
    }
    
    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=True)
            # Find the final filename
            filename = ydl.prepare_filename(info)
            
            # Since we specified merge_output_format='mp4', yt-dlp changes the extension to .mp4
            base, ext = os.path.splitext(filename)
            if ext != '.mp4' and os.path.exists(base + '.mp4'):
                filename = base + '.mp4'
                
            return filename
    except Exception as e:
        print(f"Error downloading: {e}")
        return None
