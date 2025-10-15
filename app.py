"""
Airport Departures Board - Flask Application
Main application file for the flip-board display system
"""

from flask import Flask, render_template, jsonify
from datetime import datetime

app = Flask(__name__)

# Configuration variables - easily customizable
CONFIG = {
    'title': 'Airport Departures Board',
    'font_family': 'Arial, sans-serif',
    'font_color': '#ffffff',
    'background_color': '#2a2a2a',
    'board_background': '#1a1a1a',
    'flip_duration': 400,  # milliseconds - faster animation
    'update_interval': 1000  # milliseconds
}


@app.route('/')
def index():
    """Render the main board display"""
    return render_template('index.html', config=CONFIG)


@app.route('/api/time')
def get_time():
    """API endpoint to get current time"""
    now = datetime.now()
    return jsonify({
        'time': now.strftime('%H:%M:%S'),
        'hours': now.strftime('%H'),
        'minutes': now.strftime('%M'),
        'seconds': now.strftime('%S')
    })


@app.route('/api/custom/<text>')
def get_custom_text(text):
    """API endpoint for custom text display - for future use"""
    return jsonify({
        'text': text.upper()
    })


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
