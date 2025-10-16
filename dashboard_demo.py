"""
Comprehensive Dashboard Demo
Demonstrates the flip-board framework with multiple information panels
including time, weather, bus departures, and scrolling messages
"""

from flask import Flask, render_template, jsonify
from datetime import datetime, timedelta
import random

app = Flask(__name__)

# Configuration
CONFIG = {
    'title': 'INFORMATION DASHBOARD',
    'font_family': 'Arial, sans-serif',
    'font_color': '#ffffff',
    'background_color': '#1a1a1a',
    'board_background': '#0a0a0a',
    'flip_duration': 400,
    'update_interval': 1000
}

# Mock data
WEATHER_CONDITIONS = ['SUNNY', 'CLOUDY', 'RAINY', 'CLEAR', 'FOGGY']
BUS_ROUTES = ['1A', '2B', '5C', '8', '12', '15A', '23', '30X']
BUS_DESTINATIONS = ['CENTRAL', 'CAUSEWAY BAY', 'TST', 'MONG KOK', 'ADMIRALTY', 'STANLEY']

SCROLL_MESSAGES = [
    'WELCOME TO HONG KONG INFORMATION DASHBOARD SYSTEM',
    'PLEASE STAND BEHIND THE YELLOW LINE AT ALL TIMES',
    'NEXT MAINTENANCE SCHEDULED FOR SUNDAY 2AM TO 4AM'
]

# Sentence word bank for 50-word sentence
WORDS = (
    "hong kong harbour skyline neon tram star ferry city lights "
    "temple street market night snack dim sum egg waffle victoria peak "
    "kowloon island mtr station platform journey traveller umbrella typhoon "
    "harbourfront promenade ferry pier sunrise sunset skyline reflections "
    "lantern festival dragon dance lion drums festival crowd"
).split()

SHOP_ITEMS = [
    'RICE 5KG', 'SOY SAUCE', 'NOODLES', 'EGGS DOZEN', 'MILK 2L',
    'COFFEE BEANS', 'TEA BAGS', 'FRUIT MIX', 'VEGETABLES', 'BISCUITS'
]


@app.route('/')
def index():
    """Render the dashboard"""
    return render_template('dashboard_demo.html', config=CONFIG)


@app.route('/widgets')
def widgets():
    """Render the compact widget dashboard"""
    return render_template('dashboard_widgets.html', config=CONFIG)


@app.route('/api/time')
def get_time():
    """Current time"""
    now = datetime.now()
    return jsonify({
        'time': now.strftime('%H:%M:%S'),
        'date': now.strftime('%Y-%m-%d')
    })


@app.route('/api/weather/current')
def get_current_weather():
    """Current weather in Hong Kong"""
    return jsonify({
        'location': 'HONG KONG',
        'temperature': str(random.randint(18, 32)),
        'condition': random.choice(WEATHER_CONDITIONS),
        'humidity': str(random.randint(60, 90)),
        'wind': str(random.randint(5, 25))
    })


@app.route('/api/weather/tomorrow')
def get_tomorrow_weather():
    """Tomorrow's weather forecast"""
    return jsonify({
        'day': 'TOMORROW',
        'high': str(random.randint(25, 35)),
        'low': str(random.randint(18, 24)),
        'condition': random.choice(WEATHER_CONDITIONS),
        'rain_chance': str(random.randint(0, 90))
    })


@app.route('/api/buses')
def get_buses():
    """Bus departure information"""
    buses = []
    for i in range(4):
        buses.append({
            'route': random.choice(BUS_ROUTES),
            'destination': random.choice(BUS_DESTINATIONS),
            'time': str(random.randint(1, 25))
        })
    return jsonify({'buses': buses})


@app.route('/api/message')
def get_message():
    """Rotating message"""
    index = (int(datetime.now().timestamp()) // 10) % len(SCROLL_MESSAGES)
    return jsonify({
        'text': SCROLL_MESSAGES[index]
    })


@app.route('/api/sentence50')
def sentence_fifty():
    """Return a sentence with 50 words from WORDS pool"""
    random.seed(int(datetime.now().timestamp()) // 10)
    words = [random.choice(WORDS) for _ in range(50)]
    return jsonify({'text': ' '.join(words).upper()})


@app.route('/api/shoppinglist')
def shopping_list():
    """Return 10 shopping list items"""
    items = SHOP_ITEMS.copy()
    random.shuffle(items)
    return jsonify({'items': items[:10]})


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5001)
