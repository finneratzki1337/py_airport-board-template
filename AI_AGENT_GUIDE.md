# AI AGENT REUSE GUIDE
# Quick Reference for Extending the Airport Flip Board Framework

## 🎯 Purpose
This framework provides a complete split-flap display system similar to airport departure boards. Use it to create dashboards, information displays, or any application requiring animated character displays.

## 🏗️ Architecture Overview

### Three-Layer Design:
1. **Backend (Flask)** - `app.py` - Provides data via REST API
2. **Frontend (HTML)** - `templates/index.html` - Structure and initialization
3. **Framework (CSS/JS)** - `static/` - Reusable flip board components

## 📋 Quick Start Checklist

### Step 1: Setup Environment
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
python app.py
```

### Step 2: Verify Base System
- Open http://localhost:5000
- Confirm time display is flipping every second
- Check browser console for errors

## 🔧 Common Modifications

### A. Change Colors/Styling

**File**: `static/css/flip-board.css`
**Location**: `:root` section (top of file)

```css
:root {
    --flip-text-color: #00ff00;      /* Change text color */
    --flip-bg-color: #000000;         /* Change page background */
    --flip-card-bg: #0a0a0a;          /* Change card background */
    --flip-duration: 0.4s;            /* Speed up/slow down flip */
}
```

### B. Add New Data Display

#### Example: Temperature Display

**Step 1**: Add API endpoint in `app.py`:
```python
@app.route('/api/temperature')
def get_temperature():
    # Replace with real sensor data
    import random
    return jsonify({
        'value': f"{random.randint(60, 80)}",
        'unit': 'F'
    })
```

**Step 2**: Add display in `templates/index.html`:
```html
<!-- Add after time-display -->
<div id="temp-display" style="margin-top: 30px;"></div>

<script>
    // Add to existing script section
    const tempContainer = document.getElementById('temp-display');
    const tempDisplay = board.createTextDisplay('--', 'TEMPERATURE');
    tempContainer.appendChild(tempDisplay);
    
    async function updateTemp() {
        const response = await fetch('/api/temperature');
        const data = await response.json();
        board.updateTextDisplay(tempDisplay, data.value + data.unit);
    }
    
    setInterval(updateTemp, 5000);
    updateTemp(); // Initial update
</script>
```

### C. Create Multi-Row Dashboard

#### Example: Airport Departures Board

**Step 1**: Create data endpoint in `app.py`:
```python
@app.route('/api/flights')
def get_flights():
    flights = [
        {'time': '12:15', 'dest': 'PARIS', 'gate': 'A2', 'flight': '1369'},
        {'time': '12:35', 'dest': 'LONDON', 'gate': 'B1', 'flight': '1457'},
        {'time': '14:50', 'dest': 'MILAN', 'gate': 'C3', 'flight': '5823'},
    ]
    return jsonify({'flights': flights})
```

**Step 2**: Add HTML structure in `templates/index.html`:
```html
<style>
    .flight-row {
        display: flex;
        gap: 30px;
        margin: 20px 0;
        justify-content: center;
    }
</style>

<div id="flights-board"></div>

<script>
    async function createFlightsBoard() {
        const response = await fetch('/api/flights');
        const data = await response.json();
        const boardContainer = document.getElementById('flights-board');
        
        data.flights.forEach(flight => {
            const row = document.createElement('div');
            row.className = 'flight-row';
            
            // Time
            const timeDisplay = board.createTextDisplay(flight.time, 'TIME');
            row.appendChild(timeDisplay);
            
            // Destination
            const destDisplay = board.createTextDisplay(flight.dest, 'DESTINATION');
            row.appendChild(destDisplay);
            
            // Gate
            const gateDisplay = board.createTextDisplay(flight.gate, 'GATE');
            row.appendChild(gateDisplay);
            
            // Flight
            const flightDisplay = board.createTextDisplay(flight.flight, 'FLIGHT');
            row.appendChild(flightDisplay);
            
            boardContainer.appendChild(row);
        });
    }
    
    createFlightsBoard();
</script>
```

## 🎨 Styling Customization Matrix

| Element | CSS Variable | Default | Purpose |
|---------|-------------|---------|---------|
| Character width | `--flip-char-width` | 60px | Size of each letter |
| Character height | `--flip-char-height` | 80px | Height of each letter |
| Font size | `--flip-font-size` | 48px | Text size |
| Text color | `--flip-text-color` | #ffffff | Letter color |
| Card background | `--flip-card-bg` | #1a1a1a | Behind letters |
| Animation speed | `--flip-duration` | 0.6s | Flip timing |
| Character spacing | `--flip-gap` | 4px | Space between chars |

## 🔌 JavaScript API Quick Reference

### FlipBoard Class Methods

```javascript
// Initialize
const board = new FlipBoard({ flipDuration: 600 });

// CREATE displays
board.createFlipChar('A')                    // Single character
board.createTimeDisplay('12:34:56')          // HH:MM:SS display
board.createTextDisplay('HELLO', 'Label')    // Text with label

// UPDATE displays
board.updateChar(element, 'B')               // Change one char
board.updateRow(elements, 'WORLD')           // Change multiple
board.updateTime(container, '14:30:00')      // Update time
board.updateTextDisplay(container, 'NEW')    // Update text

// AUTO-UPDATE
const id = board.startTimeUpdates(container, 1000, '/api/time')
board.stopUpdates(id)
```

## 📊 Data Flow Pattern

```
Flask Route → JSON Response → JavaScript Fetch → Update Display
   app.py   →   {'key': val} →  fetch('/api')  → board.update()
```

## 🚨 Common Issues & Solutions

### Issue: Flip animation doesn't work
**Solution**: Check `--flip-duration` in CSS matches `flipDuration` in JS

### Issue: Characters don't update
**Solution**: Verify API endpoint returns correct JSON format

### Issue: Layout breaks on mobile
**Solution**: Adjust responsive breakpoint in `flip-board.css` @media query

### Issue: Text overflows character boxes
**Solution**: Reduce `--flip-font-size` or increase `--flip-char-width`

## 🎯 Design Patterns for AI Agents

### Pattern 1: Real-time Sensor Data
```python
# Backend
@app.route('/api/sensor/<sensor_id>')
def get_sensor(sensor_id):
    value = read_sensor(sensor_id)  # Your sensor reading function
    return jsonify({'value': str(value)})
```

```javascript
// Frontend
async function updateSensor(displayElement, sensorId) {
    const response = await fetch(`/api/sensor/${sensorId}`);
    const data = await response.json();
    board.updateTextDisplay(displayElement, data.value);
}
```

### Pattern 2: Periodic Data Updates
```javascript
function startPeriodicUpdate(display, url, interval) {
    async function update() {
        const response = await fetch(url);
        const data = await response.json();
        board.updateTextDisplay(display, data.text);
    }
    update(); // Initial
    return setInterval(update, interval);
}
```

### Pattern 3: Event-Driven Updates
```javascript
// WebSocket example (requires additional setup)
const ws = new WebSocket('ws://localhost:5000/ws');
ws.onmessage = (event) => {
    const data = JSON.parse(event.data);
    board.updateTextDisplay(display, data.message);
};
```

## 📦 File Modification Priority

For most customizations, modify in this order:
1. **CSS variables** (colors, sizes) - `flip-board.css` `:root`
2. **Flask config** (update intervals) - `app.py` CONFIG
3. **Add endpoints** (new data) - `app.py` routes
4. **Update HTML** (new displays) - `templates/index.html`
5. **Extend JS** (custom behavior) - `flip-board.js` (advanced)

## 🧪 Testing Checklist

- [ ] Visual: Characters flip smoothly
- [ ] Visual: Text is readable and centered
- [ ] Functional: Updates occur at correct interval
- [ ] Functional: API returns correct data format
- [ ] Responsive: Works on mobile/tablet
- [ ] Performance: No lag or jank in animations

## 💡 Pro Tips

1. **Stagger animations**: Built-in wave effect in `updateRow()` - adjust delay multiplier
2. **Sound effects**: Add audio in `updateChar()` method
3. **Custom fonts**: Change `--flip-font-family` for different styles
4. **Color themes**: Create multiple `:root` variants for quick switching
5. **Data validation**: Always convert to string and uppercase in backend
6. **Performance**: Limit update frequency to avoid excessive animations

## 🔗 Extension Ideas

- Connect to database for persistent data
- Add WebSocket for real-time updates
- Integrate with IoT sensors
- Create admin panel to change messages
- Add multiple boards on same page
- Export display state to JSON
- Screenshot/record functionality
- Custom animation easing functions

## 📞 Support Resources

- Code comments are comprehensive in all files
- Check browser console for JavaScript errors
- Flask debug mode shows detailed error pages
- CSS inspector to verify variable values

---

**Remember**: The framework is designed to be extended. Don't modify core files unless necessary - use the configuration system and add new components instead!
