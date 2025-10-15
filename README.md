# Airport Departures Board - Flip Display Framework

A reusable Python/Flask framework for creating realistic airport-style split-flap display boards with animated flipping letters. Perfect for dashboards, time displays, and information boards.

![Airport Board Style](docs/preview.png)

## 🎯 Features

- **Realistic 3D flip animations** - Split-flap display with smooth CSS3 transforms
- **Highly customizable** - Easy-to-modify CSS variables for colors, fonts, sizes
- **Reusable framework** - Clean separation of concerns (CSS, JS, Flask)
- **Real-time updates** - Live data updates via API endpoints
- **Responsive design** - Adapts to different screen sizes
- **MVP: Current time display** - Shows hours:minutes:seconds with live updates

## 📁 Project Structure

```
py_airport board/
├── app.py                      # Main Flask application
├── requirements.txt            # Python dependencies
├── static/
│   ├── css/
│   │   └── flip-board.css     # Reusable flip board CSS framework
│   └── js/
│       └── flip-board.js      # Reusable flip board JavaScript class
├── templates/
│   └── index.html             # Main display template
└── README.md                  # This file
```

## 🚀 Quick Start

### 1. Setup Virtual Environment

```powershell
# Create virtual environment
python -m venv venv

# Activate virtual environment
.\venv\Scripts\Activate.ps1

# Install dependencies
pip install -r requirements.txt
```

### 2. Run the Application

```powershell
python app.py
```

### 3. View in Browser

Open your browser to: `http://localhost:5000`

You should see a realistic flip board displaying the current time with animated transitions!

## 🎨 Customization Guide

### Modify Colors and Styling

Edit CSS variables in `static/css/flip-board.css`:

```css
:root {
    /* Character dimensions */
    --flip-char-width: 60px;
    --flip-char-height: 80px;
    --flip-font-size: 48px;
    
    /* Colors - CUSTOMIZE HERE */
    --flip-text-color: #ffffff;        /* Text color */
    --flip-bg-color: #2a2a2a;          /* Page background */
    --flip-card-bg: #1a1a1a;           /* Card background */
    --flip-border-color: #3a3a3a;      /* Border color */
    
    /* Animation */
    --flip-duration: 0.6s;             /* Flip speed */
    --flip-gap: 4px;                   /* Gap between chars */
}
```

### Modify Flask Configuration

Edit `app.py` CONFIG dictionary:

```python
CONFIG = {
    'title': 'Airport Departures Board',
    'font_family': 'Arial, sans-serif',
    'font_color': '#ffffff',
    'background_color': '#2a2a2a',
    'board_background': '#1a1a1a',
    'flip_duration': 600,      # milliseconds
    'update_interval': 1000    # milliseconds
}
```

## 🤖 AI Agent Reuse Guide

### For AI Agents: How to Use This Framework

This framework is designed to be easily extended for different use cases. Here's how to add new displays:

#### 1. Add New Data Endpoint

In `app.py`, add a new route:

```python
@app.route('/api/flights')
def get_flights():
    """Return flight information"""
    return jsonify({
        'destination': 'PARIS',
        'gate': 'A2',
        'flight': '1369',
        'time': '12:15'
    })
```

#### 2. Create Display in HTML

In `templates/index.html`, add:

```html
<!-- Flight Information Display -->
<div id="flight-display" class="flip-row" style="margin-top: 30px;"></div>

<script>
    // Create custom text display
    const flightContainer = document.getElementById('flight-display');
    const flightDisplay = board.createTextDisplay('PARIS', 'DESTINATION');
    flightContainer.appendChild(flightDisplay);
    
    // Update from API
    async function updateFlight() {
        const response = await fetch('/api/flights');
        const data = await response.json();
        board.updateTextDisplay(flightDisplay, data.destination);
    }
    
    setInterval(updateFlight, 5000); // Update every 5 seconds
</script>
```

#### 3. JavaScript API Reference

**FlipBoard Class Methods:**

```javascript
// Initialize
const board = new FlipBoard({ flipDuration: 600 });

// Create displays
board.createFlipChar('A')           // Single character
board.createTimeDisplay('12:34:56') // Time display (HH:MM:SS)
board.createTextDisplay('HELLO', 'Label') // Custom text with label

// Update displays
board.updateChar(element, 'B')      // Update single character
board.updateRow(elements, 'WORLD')  // Update multiple characters
board.updateTime(container, '14:30:00') // Update time
board.updateTextDisplay(container, 'NEW TEXT') // Update text

// Auto-updates
const intervalId = board.startTimeUpdates(container, 1000, '/api/time')
board.stopUpdates(intervalId)
```

### Common Use Cases for AI Agents

#### Case 1: Display Custom Message

```javascript
const messageDisplay = board.createTextDisplay('WELCOME', 'MESSAGE');
document.getElementById('container').appendChild(messageDisplay);

// Change message
setTimeout(() => {
    board.updateTextDisplay(messageDisplay, 'HELLO');
}, 3000);
```

#### Case 2: Multiple Information Rows

```javascript
// Destination
const destDisplay = board.createTextDisplay('LONDON', 'DESTINATION');

// Gate
const gateDisplay = board.createTextDisplay('B1', 'GATE');

// Flight number
const flightDisplay = board.createTextDisplay('1457', 'FLIGHT');

// Add all to container
container.appendChild(destDisplay);
container.appendChild(gateDisplay);
container.appendChild(flightDisplay);
```

#### Case 3: Real-time Data Dashboard

```python
# In app.py
@app.route('/api/dashboard')
def get_dashboard():
    return jsonify({
        'temperature': '72',
        'humidity': '45',
        'status': 'OK'
    })
```

```javascript
// In HTML
async function updateDashboard() {
    const response = await fetch('/api/dashboard');
    const data = await response.json();
    
    board.updateTextDisplay(tempDisplay, data.temperature + 'F');
    board.updateTextDisplay(humidityDisplay, data.humidity + '%');
    board.updateTextDisplay(statusDisplay, data.status);
}

setInterval(updateDashboard, 2000);
```

## 🎯 Framework Architecture

### CSS Framework (`flip-board.css`)
- **Modular design** - All styles use CSS variables
- **Reusable classes** - `.flip-char`, `.flip-row`, `.flip-board-container`
- **3D animations** - `@keyframes flipDown` for realistic flipping
- **Responsive** - Media queries for mobile devices

### JavaScript Framework (`flip-board.js`)
- **FlipBoard class** - Object-oriented design
- **Automatic animations** - Handles timing and state
- **API integration** - Built-in fetch methods
- **Extensible** - Easy to add new display types

### Flask Backend (`app.py`)
- **RESTful API** - `/api/time`, `/api/custom/<text>`
- **Configuration** - Centralized CONFIG dictionary
- **Template rendering** - Jinja2 with config injection
- **Development mode** - Debug server for testing

## 🔧 Advanced Customization

### Change Flip Animation Style

Modify the `@keyframes flipDown` in `flip-board.css`:

```css
@keyframes flipDown {
    0% {
        transform: rotateX(0deg);
    }
    50% {
        transform: rotateX(-90deg);
    }
    100% {
        transform: rotateX(-180deg);
    }
}
```

### Add Sound Effects

In `flip-board.js`, modify `updateChar()`:

```javascript
updateChar(element, newChar) {
    // ... existing code ...
    
    // Add sound
    const audio = new Audio('/static/sounds/flip.mp3');
    audio.play();
    
    // ... rest of code ...
}
```

### Stagger Animation for Wave Effect

Already built-in! In `updateRow()`:

```javascript
elements.forEach((element, index) => {
    setTimeout(() => {
        this.updateChar(element, char);
    }, index * 50); // Adjust delay here
});
```

## 📊 Performance Notes

- **60fps animations** - Hardware-accelerated CSS3 transforms
- **Minimal DOM updates** - Only changes when character differs
- **Lightweight** - No external dependencies (vanilla JS)
- **Efficient** - RequestAnimationFrame for smooth rendering

## 🐛 Troubleshooting

### Flip animation doesn't work
- Check browser supports CSS 3D transforms
- Verify `--flip-duration` matches JS `flipDuration`
- Clear browser cache

### Time doesn't update
- Check Flask server is running
- Verify `/api/time` endpoint returns data
- Check browser console for errors

### Characters look wrong
- Adjust `--flip-font-size` in CSS
- Change `--flip-char-width` and `--flip-char-height`
- Try different font families

## 📝 License

MIT License - Feel free to use in your projects!

## 🚀 Future Enhancement Ideas

- [ ] Add airport-style departure board layout (multiple rows)
- [ ] Sound effects for flipping
- [ ] Date display
- [ ] Weather information
- [ ] Flight status board
- [ ] Stock ticker
- [ ] Custom fonts (7-segment, split-flap realistic)
- [ ] Color themes (green terminal, amber, etc.)
- [ ] WebSocket support for instant updates
- [ ] Database integration for persistent data

## 👨‍💻 For Developers

### Running in Production

```powershell
# Use Gunicorn (install first)
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

### Testing

```powershell
# Test API endpoint
Invoke-WebRequest -Uri http://localhost:5000/api/time
```

### Adding Custom Endpoints

Follow the pattern in `app.py`:

```python
@app.route('/api/your-data')
def get_your_data():
    return jsonify({
        'key': 'value'
    })
```

## 🎓 Learning Resources

- **CSS 3D Transforms**: [MDN Web Docs](https://developer.mozilla.org/en-US/docs/Web/CSS/transform)
- **Flask Documentation**: [flask.palletsprojects.com](https://flask.palletsprojects.com/)
- **JavaScript Classes**: [MDN JavaScript Classes](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Classes)

---

**Built with ❤️ for realistic dashboard displays**

Need help? Check the code comments - they're comprehensive!
