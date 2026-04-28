import os
from flask import Flask, render_template, request, jsonify, send_file, after_this_request
from downloader import download_video

app = Flask(__name__)

# Directory to temporarily store downloaded videos before sending to user
DOWNLOAD_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'downloads')

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/download', methods=['POST'])
def process_download():
    data = request.get_json()
    url = data.get('url')
    
    if not url:
        return jsonify({'error': 'URL is required'}), 400
        
    file_path = download_video(url, DOWNLOAD_DIR)
    
    if not file_path or not os.path.exists(file_path):
        return jsonify({'error': 'Failed to process the video. Please check the URL and try again.'}), 500
        
    filename = os.path.basename(file_path)
    
    return jsonify({
        'success': True,
        'message': 'Video processed successfully',
        'filename': filename
    })

@app.route('/api/file/<filename>', methods=['GET'])
def get_file(filename):
    file_path = os.path.join(DOWNLOAD_DIR, filename)
    if not os.path.exists(file_path):
        return jsonify({'error': 'File not found'}), 404
        
    @after_this_request
    def remove_file(response):
        try:
            os.remove(file_path)
        except Exception as error:
            print(f"Error removing or closing downloaded file handle: {error}")
        return response

    return send_file(file_path, as_attachment=True)

if __name__ == '__main__':
    if not os.path.exists(DOWNLOAD_DIR):
        os.makedirs(DOWNLOAD_DIR)
    app.run(host='127.0.0.1', port=5000, debug=True)
