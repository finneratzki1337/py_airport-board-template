# Configuration Examples for Airport Flip Board

## Color Themes

### Theme 1: Classic Airport (Default)
```css
--flip-text-color: #ffffff;
--flip-bg-color: #2a2a2a;
--flip-card-bg: #1a1a1a;
```

### Theme 2: Green Terminal
```css
--flip-text-color: #00ff00;
--flip-bg-color: #000000;
--flip-card-bg: #0a0a0a;
```

### Theme 3: Amber Display
```css
--flip-text-color: #ffaa00;
--flip-bg-color: #1a1410;
--flip-card-bg: #0a0a05;
```

### Theme 4: Blue Modern
```css
--flip-text-color: #00d4ff;
--flip-bg-color: #0a1a2a;
--flip-card-bg: #050f1a;
```

### Theme 5: Retro Red
```css
--flip-text-color: #ff0000;
--flip-bg-color: #1a0000;
--flip-card-bg: #0f0000;
```

## Size Presets

### Compact Display
```css
--flip-char-width: 40px;
--flip-char-height: 60px;
--flip-font-size: 32px;
```

### Standard Display (Default)
```css
--flip-char-width: 60px;
--flip-char-height: 80px;
--flip-font-size: 48px;
```

### Large Display
```css
--flip-char-width: 80px;
--flip-char-height: 120px;
--flip-font-size: 72px;
```

### Extra Large Display
```css
--flip-char-width: 100px;
--flip-char-height: 150px;
--flip-font-size: 96px;
```

## Animation Speeds

### Fast Flip
```css
--flip-duration: 0.3s;
```
```python
CONFIG = {'flip_duration': 300}
```

### Standard Flip (Default)
```css
--flip-duration: 0.6s;
```
```python
CONFIG = {'flip_duration': 600}
```

### Slow Flip
```css
--flip-duration: 1.0s;
```
```python
CONFIG = {'flip_duration': 1000}
```

## Font Choices

### Monospace (Default)
```css
--flip-font-family: 'Courier New', Courier, monospace;
```

### Modern Sans
```css
--flip-font-family: 'Arial', 'Helvetica', sans-serif;
```

### Bold Display
```css
--flip-font-family: 'Impact', 'Arial Black', sans-serif;
```

### System Font
```css
--flip-font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
```

## Update Intervals

### Real-time (Every 100ms)
```python
CONFIG = {'update_interval': 100}
```

### Fast (Every 500ms)
```python
CONFIG = {'update_interval': 500}
```

### Standard (Every 1 second)
```python
CONFIG = {'update_interval': 1000}
```

### Slow (Every 5 seconds)
```python
CONFIG = {'update_interval': 5000}
```

## Complete Configuration Examples

### Example 1: Minimal Time Display
```python
CONFIG = {
    'title': 'TIME',
    'font_family': 'Courier New, monospace',
    'font_color': '#ffffff',
    'background_color': '#000000',
    'board_background': '#000000',
    'flip_duration': 400,
    'update_interval': 1000
}
```

### Example 2: Information Dashboard
```python
CONFIG = {
    'title': 'INFORMATION DASHBOARD',
    'font_family': 'Arial, sans-serif',
    'font_color': '#00d4ff',
    'background_color': '#0a1a2a',
    'board_background': '#050f1a',
    'flip_duration': 600,
    'update_interval': 2000
}
```

### Example 3: Retro Terminal
```python
CONFIG = {
    'title': 'SYSTEM MONITOR',
    'font_family': 'Courier New, monospace',
    'font_color': '#00ff00',
    'background_color': '#000000',
    'board_background': '#001100',
    'flip_duration': 300,
    'update_interval': 500
}
```

### Example 4: Airport Departures
```python
CONFIG = {
    'title': 'DEPARTURES',
    'font_family': 'Arial, sans-serif',
    'font_color': '#ffffff',
    'background_color': '#1a1a1a',
    'board_background': '#0a0a0a',
    'flip_duration': 600,
    'update_interval': 3000
}
```

## How to Apply Configurations

### Method 1: Edit app.py CONFIG Dictionary
Simply modify the values in `app.py`:
```python
CONFIG = {
    'title': 'Your Title Here',
    # ... other settings
}
```

### Method 2: Override in CSS
Add custom CSS in `templates/index.html`:
```html
<style>
    :root {
        --flip-text-color: #your-color !important;
    }
</style>
```

### Method 3: Create Theme Switcher
Add multiple theme classes in CSS and toggle via JavaScript.
