from flask import Flask, request, jsonify
from flask_cors import CORS
import requests
import tempfile
import os
from ebooklib import epub
from bs4 import BeautifulSoup
from requests.auth import HTTPBasicAuth

app = Flask(__name__)
CORS(app)

def extract_alt_texts_from_epub(epub_content):
    with tempfile.NamedTemporaryFile(suffix=".epub", delete=False) as tmp:
        tmp.write(epub_content)
        tmp_path = tmp.name
    try:
        book = epub.read_epub(tmp_path)
        alt_texts = []
        for item in book.get_items_of_type(epub.ITEM_DOCUMENT):
            soup = BeautifulSoup(item.get_content(), 'html.parser')
            images = soup.find_all('img')
            for img in images:
                alt = img.get('alt')
                alt_texts.append(alt if alt else '(no alt text)')
        return alt_texts
    finally:
        os.remove(tmp_path)

@app.route('/extract_alttexts', methods=['POST'])
def extract_alttexts():
    data = request.json
    if not data or 'url' not in data:
        return jsonify({'error': 'No URL provided'}), 400

    epub_url = data['url']
    username = data.get('username')
    password = data.get('password')

    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/115.0 Safari/537.36',
    }

    auth = None
    if username and password:
        auth = HTTPBasicAuth(username, password)

    try:
        resp = requests.get(epub_url, headers=headers, auth=auth)
        resp.raise_for_status()
        alt_texts = extract_alt_texts_from_epub(resp.content)
        return jsonify({'alt_texts': alt_texts})
    except requests.HTTPError as e:
        return jsonify({'error': f'HTTP error: {e}'}), 500
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(port=5000, debug=True)
