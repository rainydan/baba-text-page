from flask import Flask, render_template, request, jsonify, send_file
from baba_text.animated_text import AnimatedText
from baba_text.constants import TRANSPARENT_COLOR
import io

app = Flask(__name__)

@app.route('/')
def index():
    return send_file('index.html', mimetype='text/html')

@app.route('/api/generate', methods=['POST'])
def generate():
    try:
        data = request.get_json()
        text = data.get('text', '').strip()

        if not text:
            return jsonify({'error': 'Text cannot be empty'}), 400

        # Convert \n and \t in the string (from JavaScript escape sequences)
        text = text.replace('\\n', '\n').replace('\\t', '\t')

        # Generate the GIF
        gif_buffer = AnimatedText(
            text,
            background_color=TRANSPARENT_COLOR
        ).write_to_buffer()

        # Return the GIF
        return send_file(
            gif_buffer,
            mimetype='image/gif',
            as_attachment=True,
            download_name='baba-text.gif'
        )

    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)
