# DIRECTORY STRUCTURE

```
py_airport board/
│
├── 📄 app.py                           # Main Flask application (START HERE)
│   └── Routes: /, /api/time, /api/custom/<text>
│   └── CONFIG dictionary for easy customization
│
├── 📄 requirements.txt                 # Python dependencies (Flask 3.0.0)
│
├── 📄 start.ps1                        # Quick start script (RUN THIS)
│
├── 📄 .gitignore                       # Git ignore rules
│
├── 📁 static/                          # Static assets (CSS, JavaScript)
│   │
│   ├── 📁 css/
│   │   └── 📄 flip-board.css          # 🎨 REUSABLE CSS FRAMEWORK
│   │       ├── CSS Variables (colors, sizes, fonts)
│   │       ├── Flip animations (@keyframes)
│   │       ├── Character components (.flip-char)
│   │       ├── Layout classes (.flip-row, .flip-board-container)
│   │       └── Responsive design (@media queries)
│   │
│   └── 📁 js/
│       └── 📄 flip-board.js           # 🔧 REUSABLE JAVASCRIPT CLASS
│           ├── FlipBoard class
│           ├── createFlipChar()
│           ├── createTimeDisplay()
│           ├── createTextDisplay()
│           ├── updateChar()
│           ├── updateRow()
│           ├── updateTime()
│           ├── updateTextDisplay()
│           ├── startTimeUpdates()
│           └── stopUpdates()
│
├── 📁 templates/                       # HTML templates
│   └── 📄 index.html                  # Main display page
│       ├── Jinja2 template with config variables
│       ├── Time display initialization
│       └── JavaScript for auto-updates
│
├── 📚 DOCUMENTATION/
│   │
│   ├── 📄 README.md                   # 📖 MAIN DOCUMENTATION
│   │   ├── Features overview
│   │   ├── Quick start guide
│   │   ├── Customization guide
│   │   ├── JavaScript API reference
│   │   ├── AI Agent reuse guide
│   │   ├── Troubleshooting
│   │   └── Extension ideas
│   │
│   ├── 📄 AI_AGENT_GUIDE.md          # 🤖 FOR AI AGENTS
│   │   ├── Quick reference format
│   │   ├── Common modifications
│   │   ├── Code examples
│   │   ├── Design patterns
│   │   ├── Testing checklist
│   │   └── Pro tips
│   │
│   ├── 📄 CONFIGURATION_EXAMPLES.md   # 🎨 THEMES & PRESETS
│   │   ├── 5 Color themes
│   │   ├── 4 Size presets
│   │   ├── 3 Animation speeds
│   │   ├── Font choices
│   │   └── Complete examples
│   │
│   ├── 📄 PROJECT_SUMMARY.md         # 📊 TECHNICAL OVERVIEW
│   │   ├── Architecture decisions
│   │   ├── Component breakdown
│   │   ├── Performance notes
│   │   ├── Testing summary
│   │   └── Extension possibilities
│   │
│   └── 📄 QUICK_REFERENCE.md         # ⚡ CHEAT SHEET
│       ├── Quick start commands
│       ├── Common modifications
│       ├── JavaScript API
│       ├── Troubleshooting
│       └── Popular themes
│
└── 📄 example_departures_board.py    # 📋 FULL EXAMPLE
    ├── Multi-row flight display
    ├── Random data generation
    ├── Complete HTML template
    └── Grid layout example

```

## 📊 FILE STATISTICS

| Type | Count | Purpose |
|------|-------|---------|
| Python | 2 | Backend (app.py + example) |
| JavaScript | 1 | Framework (flip-board.js) |
| CSS | 1 | Styling (flip-board.css) |
| HTML | 1 | Template (index.html) |
| Documentation | 5 | Guides & references |
| Configuration | 3 | requirements.txt, .gitignore, start.ps1 |
| **TOTAL** | **13** | Complete framework |

## 🎯 KEY FILES BY PURPOSE

### To Start the App:
1. `start.ps1` → Quick start script
2. `app.py` → Main application

### To Customize:
1. `static/css/flip-board.css` → Colors, sizes, fonts
2. `app.py` → CONFIG dictionary
3. `templates/index.html` → Layout, displays

### To Learn:
1. `README.md` → Start here
2. `QUICK_REFERENCE.md` → Quick tips
3. `AI_AGENT_GUIDE.md` → Reuse patterns

### To Extend:
1. `flip-board.js` → JavaScript API
2. `example_departures_board.py` → Full example
3. `CONFIGURATION_EXAMPLES.md` → Themes

## 🔍 FILE DEPENDENCIES

```
app.py
  ├── requires: Flask (from requirements.txt)
  └── renders: templates/index.html

templates/index.html
  ├── imports: static/css/flip-board.css
  ├── imports: static/js/flip-board.js
  └── uses: CONFIG from app.py

static/js/flip-board.js
  └── manipulates: DOM elements created by CSS

static/css/flip-board.css
  └── standalone (no dependencies)
```

## 📦 SIZE BREAKDOWN

| Component | Lines of Code | Description |
|-----------|---------------|-------------|
| app.py | ~50 | Flask routes & config |
| flip-board.css | ~350 | Complete CSS framework |
| flip-board.js | ~250 | JavaScript class |
| index.html | ~80 | HTML template |
| Documentation | ~1200 | 5 documentation files |
| **TOTAL** | **~1930** | Production-ready code |

## 🎨 CUSTOMIZATION LAYERS

```
Level 1: CSS Variables (EASIEST)
  └── Edit :root in flip-board.css
  └── No code changes needed

Level 2: Flask Config (EASY)
  └── Edit CONFIG in app.py
  └── Minimal code changes

Level 3: HTML Structure (MEDIUM)
  └── Modify templates/index.html
  └── Add new displays

Level 4: JavaScript Extension (MEDIUM)
  └── Use FlipBoard class methods
  └── Create custom displays

Level 5: Core Framework (ADVANCED)
  └── Modify flip-board.css/js
  └── Add new animations
```

## 🚀 TYPICAL WORKFLOW

```
1. START
   └── Run: .\start.ps1
   └── OR: python app.py

2. CUSTOMIZE COLORS
   └── Edit: static/css/flip-board.css (:root)
   └── OR: app.py (CONFIG)

3. ADD NEW DISPLAY
   └── Edit: app.py (new route)
   └── Edit: templates/index.html (add display)

4. TEST
   └── Browser: http://localhost:5000
   └── Check: Browser console (F12)

5. DEPLOY
   └── Production: Use gunicorn
   └── Static: Nginx/Apache
```

## 💡 QUICK WINS

**5-Second Change**: Edit CONFIG in app.py
**1-Minute Change**: Change CSS variables
**5-Minute Change**: Add new text display
**15-Minute Change**: Create custom dashboard
**1-Hour Change**: Build multi-row board

## 📚 WHERE TO FIND WHAT

| I want to... | Look at... |
|--------------|------------|
| Start the app | start.ps1 or README.md |
| Change colors | flip-board.css or CONFIGURATION_EXAMPLES.md |
| Add display | AI_AGENT_GUIDE.md |
| See example | example_departures_board.py |
| Understand code | PROJECT_SUMMARY.md |
| Quick tips | QUICK_REFERENCE.md |
| Full docs | README.md |

---

**Pro Tip**: Keep QUICK_REFERENCE.md open while coding!
