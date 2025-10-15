# Comprehensive Dashboard Demo

This is a full-featured demonstration of the flip-board framework showing multiple information panels.

## What's Included

### Information Panels:
1. **Current Time** - Live clock with date display
2. **Current Weather** - Temperature, condition, humidity, wind speed (Hong Kong)
3. **Bus Departures** - 4 bus routes with destinations and arrival times
4. **Tomorrow Weather** - Forecast with high/low temps, condition, rain chance
5. **Message Ticker** - 50-character scrolling message (rotates every 10 seconds)

### Features:
- Professional dashboard layout with grid system
- Hard-bordered panels with clear headers
- Multiple sizes of flip characters (small, medium, large)
- Realistic mock data generation
- Staggered wave animations on message updates
- Responsive design

## How to Run

```powershell
# Make sure you're in the project directory
cd "c:\00_local_development\py_airport board"

# Activate virtual environment (if not already active)
.\venv\Scripts\Activate.ps1

# Run the dashboard demo (note: different port 5001)
python dashboard_demo.py
```

Then open: **http://localhost:5001**

## Update Intervals

- **Time**: Every second
- **Date**: Every minute
- **Current Weather**: Every 30 seconds
- **Tomorrow Weather**: Every minute
- **Bus Departures**: Every 15 seconds
- **Message Ticker**: Every 10 seconds (switches between 3 messages)

## Mock Data

All data is randomly generated for demonstration:
- Weather: Random temps 18-32°C, various conditions
- Buses: Random routes (1A, 2B, 5C, etc.) and destinations
- Messages: Rotates between 3 pre-defined messages

## Customization

### Change Panel Layout

Edit `templates/dashboard_demo.html` grid:
```css
.dashboard-grid {
    grid-template-columns: repeat(2, 1fr); /* Change to 3 for 3 columns */
    gap: 30px;
}
```

### Modify Flip Character Sizes

```css
.small-flip .flip-char {
    --flip-char-width: 28px;    /* Adjust width */
    --flip-char-height: 38px;   /* Adjust height */
    --flip-font-size: 20px;     /* Adjust font */
}
```

### Add Real Data Sources

Replace the mock functions in `dashboard_demo.py`:

```python
@app.route('/api/weather/current')
def get_current_weather():
    # Replace with real API call
    import requests
    response = requests.get('https://api.weather.com/...')
    data = response.json()
    return jsonify({
        'temperature': str(data['temp']),
        'condition': data['condition'],
        # ...
    })
```

## Structure

```
Dashboard Layout:
┌─────────────────────────────────────────────┐
│         INFORMATION DASHBOARD               │
├──────────────────────┬──────────────────────┤
│   Current Time       │  Weather - Hong Kong │
│   HH:MM:SS          │  Temp: XX°C          │
│   YYYY-MM-DD        │  Condition: XXXXX    │
│                      │  Humidity: XX%       │
│                      │  Wind: XX KM/H       │
├──────────────────────┼──────────────────────┤
│   Bus Departures     │  Tomorrow Forecast   │
│   Route Dest    Min  │  High: XX°C          │
│   1A    CENTRAL  5   │  Low: XX°C           │
│   2B    TST      12  │  Condition: XXXXX    │
│   5C    MONG KOK 8   │  Rain: XX%           │
│   8     STANLEY  15  │                      │
├──────────────────────┴──────────────────────┤
│   Information                               │
│   [50 character scrolling message]          │
└─────────────────────────────────────────────┘
```

## Tips

1. **Performance**: The dashboard updates multiple panels independently for efficiency
2. **Wave Effect**: Message ticker uses staggered updates (30ms per character)
3. **Real Data**: Easy to swap mock data with real API calls
4. **Scalable**: Add more panels by copying panel structure
5. **Mobile**: Responsive grid collapses to single column on smaller screens

## Port Conflict?

If port 5001 is in use, change it in `dashboard_demo.py`:
```python
app.run(debug=True, host='0.0.0.0', port=5002)  # Use different port
```

---

**Pro Tip**: This demo shows the framework's versatility. You can mix different character sizes, update intervals, and data sources in a single dashboard!
