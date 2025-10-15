# QUICK REFERENCE CARD

## 🚀 START THE APP (Choose one method)

### Method 1: Quick Start Script
```powershell
.\start.ps1
```

### Method 2: Manual Start
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
python app.py
```

Then open: http://localhost:5000

---

## 🎨 CHANGE COLORS (3 ways)

### Way 1: Edit CSS Variables
File: `static/css/flip-board.css`
```css
:root {
    --flip-text-color: #00ff00;  /* Green text */
    --flip-bg-color: #000000;     /* Black background */
}
```

### Way 2: Edit Flask Config
File: `app.py`
```python
CONFIG = {
    'font_color': '#00ff00',
    'background_color': '#000000',
}
```

### Way 3: See Presets
File: `CONFIGURATION_EXAMPLES.md` - Copy & paste themes

---

## 📝 ADD NEW DISPLAY (3 steps)

### Step 1: Create API Endpoint
File: `app.py`
```python
@app.route('/api/mydata')
def get_mydata():
    return jsonify({'text': 'HELLO'})
```

### Step 2: Add HTML Container
File: `templates/index.html`
```html
<div id="my-display"></div>
```

### Step 3: Add JavaScript
File: `templates/index.html` (in <script> section)
```javascript
const myDisplay = board.createTextDisplay('HELLO', 'Label');
document.getElementById('my-display').appendChild(myDisplay);

async function updateMyDisplay() {
    const response = await fetch('/api/mydata');
    const data = await response.json();
    board.updateTextDisplay(myDisplay, data.text);
}
setInterval(updateMyDisplay, 5000);
```

---

## 🔧 COMMON MODIFICATIONS

### Change Flip Speed
CSS: `--flip-duration: 0.4s;`
Python: `'flip_duration': 400`

### Change Character Size
CSS: `--flip-char-width: 80px;`
CSS: `--flip-char-height: 120px;`
CSS: `--flip-font-size: 72px;`

### Change Update Interval
Python: `'update_interval': 2000` (milliseconds)

### Change Font
CSS: `--flip-font-family: 'Arial', sans-serif;`

---

## 🎯 JAVASCRIPT API

```javascript
// Create board
const board = new FlipBoard();

// Create displays
board.createFlipChar('A')
board.createTimeDisplay('12:34:56')
board.createTextDisplay('HELLO', 'Label')

// Update displays
board.updateChar(element, 'B')
board.updateTime(container, '14:30:00')
board.updateTextDisplay(container, 'WORLD')

// Auto-update
board.startTimeUpdates(container, 1000, '/api/time')
```

---

## 📂 FILE LOCATIONS

- **Main app**: `app.py`
- **CSS framework**: `static/css/flip-board.css`
- **JS framework**: `static/js/flip-board.js`
- **HTML template**: `templates/index.html`
- **Dependencies**: `requirements.txt`

---

## 🐛 TROUBLESHOOTING

### App won't start
```powershell
pip install --upgrade Flask
```

### Flip doesn't work
- Clear browser cache
- Check browser console (F12)
- Verify CSS and JS file paths

### No updates
- Check Flask is running
- Test API: http://localhost:5000/api/time
- Check browser console for errors

---

## 📚 DOCUMENTATION FILES

1. **README.md** - Complete documentation
2. **AI_AGENT_GUIDE.md** - Quick reference for AI
3. **CONFIGURATION_EXAMPLES.md** - Color themes & presets
4. **PROJECT_SUMMARY.md** - Technical overview
5. **example_departures_board.py** - Full example

---

## 🎨 POPULAR COLOR THEMES

### Classic Airport (Default)
Text: `#ffffff` | Background: `#2a2a2a`

### Green Terminal
Text: `#00ff00` | Background: `#000000`

### Blue Modern
Text: `#00d4ff` | Background: `#0a1a2a`

### Amber Display
Text: `#ffaa00` | Background: `#1a1410`

---

## ⚡ QUICK TIPS

- **Multiple displays**: Create multiple board instances
- **Stagger effect**: Built-in wave animation in updateRow()
- **Custom layouts**: Use CSS Grid/Flexbox
- **Performance**: Keep flip_duration >= 300ms
- **Testing**: Use `/api/custom/TEST` endpoint

---

## 🔗 COMMON USE CASES

**Time Display** ✓ (Already built)
**Weather Dashboard** → See AI_AGENT_GUIDE.md
**Flight Departures** → See example_departures_board.py
**Stock Ticker** → Similar to flights example
**Message Board** → Use createTextDisplay()

---

**Need more help?** Check the detailed documentation files!
All code has comprehensive comments.
