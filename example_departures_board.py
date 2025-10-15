"""
EXAMPLE: Multi-Row Airport Departures Board
This example shows how to extend the basic framework to create
a full airport departures display with multiple flights.

To use this example:
1. Replace the content of app.py with this file
2. Update templates/index.html with the example HTML below
3. Run the application

This demonstrates:
- Multiple data rows
- Custom data structures
- Periodic updates
- Styled layout
"""

from flask import Flask, render_template, jsonify
from datetime import datetime, timedelta
import random

app = Flask(__name__)

# Configuration
CONFIG = {
    'title': 'AIRPORT DEPARTURES',
    'font_family': 'Arial, sans-serif',
    'font_color': '#ffffff',
    'background_color': '#1a1a1a',
    'board_background': '#0a0a0a',
    'flip_duration': 600,
    'update_interval': 3000
}

# Sample flight data
DESTINATIONS = ['PARIS', 'LONDON', 'MILAN', 'NEW YORK', 'TOKYO', 'DUBAI', 'SYDNEY']
GATES = ['A1', 'A2', 'B1', 'B2', 'C1', 'C2', 'C3', 'D1', 'D2']

def generate_flights(count=4):
    """Generate sample flight data"""
    flights = []
    base_time = datetime.now()
    
    for i in range(count):
        flight_time = base_time + timedelta(minutes=20 * i)
        flights.append({
            'time': flight_time.strftime('%H:%M'),
            'destination': random.choice(DESTINATIONS),
            'gate': random.choice(GATES),
            'flight': str(random.randint(1000, 9999)),
            'status': 'ON TIME' if random.random() > 0.2 else 'DELAYED'
        })
    
    return flights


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


@app.route('/api/flights')
def get_flights():
    """API endpoint for flight information"""
    return jsonify({
        'flights': generate_flights(4),
        'updated': datetime.now().strftime('%H:%M:%S')
    })


@app.route('/api/weather')
def get_weather():
    """Example: Weather information"""
    return jsonify({
        'temperature': str(random.randint(60, 85)),
        'conditions': random.choice(['SUNNY', 'CLOUDY', 'RAINY', 'CLEAR']),
        'humidity': str(random.randint(30, 70))
    })


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)


"""
HTML TEMPLATE FOR index.html:
------------------------------

<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{{ config.title }}</title>
    <link rel="stylesheet" href="{{ url_for('static', filename='css/flip-board.css') }}">
    
    <style>
        :root {
            --flip-text-color: {{ config.font_color }};
            --flip-bg-color: {{ config.background_color }};
            --board-bg-color: {{ config.board_background }};
            --flip-duration: {{ config.flip_duration / 1000 }}s;
        }
        
        body {
            font-family: {{ config.font_family }};
        }
        
        .departures-board {
            max-width: 1200px;
            margin: 0 auto;
        }
        
        .board-header {
            display: grid;
            grid-template-columns: 1fr 2fr 1fr 1fr 1.5fr;
            gap: 20px;
            padding: 20px;
            border-bottom: 2px solid #3a3a3a;
            margin-bottom: 20px;
        }
        
        .header-label {
            color: #888;
            font-size: 14px;
            text-align: center;
            letter-spacing: 2px;
        }
        
        .flight-row-container {
            display: grid;
            grid-template-columns: 1fr 2fr 1fr 1fr 1.5fr;
            gap: 20px;
            padding: 20px;
            border-bottom: 1px solid #2a2a2a;
            align-items: center;
        }
        
        .status-indicator {
            padding: 5px 10px;
            border-radius: 4px;
            text-align: center;
            font-size: 12px;
            letter-spacing: 1px;
        }
        
        .status-ontime {
            background-color: #0a5a0a;
            color: #00ff00;
        }
        
        .status-delayed {
            background-color: #5a0a0a;
            color: #ff6666;
        }
    </style>
</head>
<body>
    <div class="flip-board-container">
        <h1 class="board-title">{{ config.title }}</h1>
        
        <div class="departures-board">
            <!-- Header -->
            <div class="board-header">
                <div class="header-label">TIME</div>
                <div class="header-label">DESTINATION</div>
                <div class="header-label">GATE</div>
                <div class="header-label">FLIGHT</div>
                <div class="header-label">STATUS</div>
            </div>
            
            <!-- Flights container -->
            <div id="flights-container"></div>
        </div>
        
        <!-- Current Time Display -->
        <div id="time-display" style="margin-top: 40px;"></div>
    </div>

    <script src="{{ url_for('static', filename='js/flip-board.js') }}"></script>
    
    <script>
        const board = new FlipBoard({
            flipDuration: {{ config.flip_duration }}
        });

        // Time display
        const timeContainer = document.getElementById('time-display');
        const timeDisplay = board.createTimeDisplay('00:00:00');
        timeContainer.appendChild(timeDisplay);
        board.startTimeUpdates(timeDisplay, {{ config.update_interval }}, '/api/time');

        // Flights display
        let flightDisplays = [];

        async function updateFlights() {
            const response = await fetch('/api/flights');
            const data = await response.json();
            const container = document.getElementById('flights-container');
            
            // Create or update flight rows
            data.flights.forEach((flight, index) => {
                if (!flightDisplays[index]) {
                    // Create new flight row
                    const rowContainer = document.createElement('div');
                    rowContainer.className = 'flight-row-container';
                    
                    // Time
                    const timeDiv = document.createElement('div');
                    const timeFlip = board.createTextDisplay(flight.time, '');
                    timeDiv.appendChild(timeFlip);
                    rowContainer.appendChild(timeDiv);
                    
                    // Destination
                    const destDiv = document.createElement('div');
                    const destFlip = board.createTextDisplay(flight.destination, '');
                    destDiv.appendChild(destFlip);
                    rowContainer.appendChild(destDiv);
                    
                    // Gate
                    const gateDiv = document.createElement('div');
                    const gateFlip = board.createTextDisplay(flight.gate, '');
                    gateDiv.appendChild(gateFlip);
                    rowContainer.appendChild(gateDiv);
                    
                    // Flight
                    const flightDiv = document.createElement('div');
                    const flightFlip = board.createTextDisplay(flight.flight, '');
                    flightDiv.appendChild(flightFlip);
                    rowContainer.appendChild(flightDiv);
                    
                    // Status
                    const statusDiv = document.createElement('div');
                    const statusClass = flight.status === 'ON TIME' ? 'status-ontime' : 'status-delayed';
                    statusDiv.innerHTML = `<div class="status-indicator ${statusClass}">${flight.status}</div>`;
                    rowContainer.appendChild(statusDiv);
                    
                    container.appendChild(rowContainer);
                    
                    flightDisplays[index] = {
                        time: timeFlip,
                        destination: destFlip,
                        gate: gateFlip,
                        flight: flightFlip,
                        status: statusDiv
                    };
                } else {
                    // Update existing displays
                    board.updateTextDisplay(flightDisplays[index].time, flight.time);
                    board.updateTextDisplay(flightDisplays[index].destination, flight.destination);
                    board.updateTextDisplay(flightDisplays[index].gate, flight.gate);
                    board.updateTextDisplay(flightDisplays[index].flight, flight.flight);
                    
                    const statusClass = flight.status === 'ON TIME' ? 'status-ontime' : 'status-delayed';
                    flightDisplays[index].status.innerHTML = `<div class="status-indicator ${statusClass}">${flight.status}</div>`;
                }
            });
        }

        // Initial load and periodic updates
        updateFlights();
        setInterval(updateFlights, 10000); // Update every 10 seconds
    </script>
</body>
</html>

"""
