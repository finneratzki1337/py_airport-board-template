/**
 * Airport Flip Board JavaScript Framework
 * Handles character flipping animations and content updates
 * 
 * USAGE GUIDE FOR AI AGENTS:
 * --------------------------
 * 1. Create HTML elements with class 'flip-char' and data-char attribute
 * 2. Initialize with: const board = new FlipBoard()
 * 3. Update characters: board.updateChar(element, 'A')
 * 4. Update multiple: board.updateRow([elements], 'HELLO')
 * 5. For time display: board.updateTime(element, '12:34:56')
 * 
 * CUSTOMIZATION:
 * --------------
 * - Modify flipDuration to change animation speed
 * - Override animateFlip() for custom animations
 * - Extend updateContent() for different data sources
 */

class FlipBoard {
    constructor(config = {}) {
        this.flipDuration = config.flipDuration || 600; // milliseconds
        this.characters = '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ :-';
    }

    /**
     * Create a flip character element
     * @param {string} initialChar - Initial character to display
     * @returns {HTMLElement} - The flip character element
     */
    createFlipChar(initialChar = '0') {
        const charElement = document.createElement('div');
        charElement.className = 'flip-char';
        charElement.setAttribute('data-char', initialChar);
        
        charElement.innerHTML = `
            <div class="flip-card">
                <div class="flip-card-top">
                    <div class="flip-char-content">${initialChar}</div>
                </div>
                <div class="flip-card-bottom">
                    <div class="flip-char-content">${initialChar}</div>
                </div>
                <div class="flip-card-top-flip">
                    <div class="flip-char-content">${initialChar}</div>
                </div>
                <div class="flip-card-bottom-flip">
                    <div class="flip-char-content">${initialChar}</div>
                </div>
            </div>
        `;
        
        return charElement;
    }

    /**
     * Update a single character with flip animation
     * @param {HTMLElement} element - The flip-char element
     * @param {string} newChar - New character to display
     */
    updateChar(element, newChar) {
        const currentChar = element.getAttribute('data-char');
        
        // Skip if character hasn't changed
        if (currentChar === newChar) {
            return;
        }

        // Don't skip if animating - just queue the update
        // Clear any pending update timeout
        if (element._updateTimeout) {
            clearTimeout(element._updateTimeout);
        }

        // If currently animating, wait for it to finish
        if (element.classList.contains('animating')) {
            element._updateTimeout = setTimeout(() => {
                this.updateChar(element, newChar);
            }, 50);
            return;
        }

        // Get flip card elements
        const topStatic = element.querySelector('.flip-card-top .flip-char-content');
        const bottomStatic = element.querySelector('.flip-card-bottom .flip-char-content');
        const topFlip = element.querySelector('.flip-card-top-flip');
        const bottomFlip = element.querySelector('.flip-card-bottom-flip');
        const topFlipContent = topFlip.querySelector('.flip-char-content');
        const bottomFlipContent = bottomFlip.querySelector('.flip-char-content');

        // Set up the flip
        topFlipContent.textContent = currentChar;
        bottomFlipContent.textContent = newChar;

        // Remove any existing animation classes
        topFlip.classList.remove('flipping');
        bottomFlip.classList.remove('flipping');
        
        // Force reflow to restart animation
        void topFlip.offsetWidth;

        // Start animation
        element.classList.add('animating');
        topFlip.classList.add('flipping');
        bottomFlip.classList.add('flipping');

        // Update static parts after animation
        setTimeout(() => {
            topStatic.textContent = newChar;
            bottomStatic.textContent = newChar;
            element.setAttribute('data-char', newChar);
            element.classList.remove('animating');
            
            // Reset flip elements
            topFlip.classList.remove('flipping');
            bottomFlip.classList.remove('flipping');
            topFlipContent.textContent = newChar;
        }, this.flipDuration);
    }

    /**
     * Update multiple characters in a row
     * @param {HTMLElement[]} elements - Array of flip-char elements
     * @param {string} text - Text to display
     */
    updateRow(elements, text) {
        const chars = text.split('');
        elements.forEach((element, index) => {
            const char = chars[index] || ' ';
            // Stagger the animations slightly for a wave effect
            setTimeout(() => {
                this.updateChar(element, char);
            }, index * 50);
        });
    }

    /**
     * Update time display (HH:MM:SS format)
     * @param {HTMLElement} container - Container with time digit elements
     * @param {string} timeString - Time in HH:MM:SS format
     */
    updateTime(container, timeString) {
        const digits = timeString.replace(/:/g, '');
        const digitElements = container.querySelectorAll('.flip-char');
        
        for (let i = 0; i < digits.length && i < digitElements.length; i++) {
            this.updateChar(digitElements[i], digits[i]);
        }
    }

    /**
     * Create a complete time display row
     * @param {string} initialTime - Initial time in HH:MM:SS format
     * @returns {HTMLElement} - Complete time display element
     */
    createTimeDisplay(initialTime = '00:00:00') {
        const container = document.createElement('div');
        container.className = 'flip-row';
        
        const [hours, minutes, seconds] = initialTime.split(':');
        
        // Hours
        container.appendChild(this.createFlipChar(hours[0]));
        container.appendChild(this.createFlipChar(hours[1]));
        
        // Separator
        const sep1 = document.createElement('div');
        sep1.className = 'flip-separator';
        sep1.textContent = ':';
        container.appendChild(sep1);
        
        // Minutes
        container.appendChild(this.createFlipChar(minutes[0]));
        container.appendChild(this.createFlipChar(minutes[1]));
        
        // Separator
        const sep2 = document.createElement('div');
        sep2.className = 'flip-separator';
        sep2.textContent = ':';
        container.appendChild(sep2);
        
        // Seconds
        container.appendChild(this.createFlipChar(seconds[0]));
        container.appendChild(this.createFlipChar(seconds[1]));
        
        return container;
    }

    /**
     * Fetch and update time from server
     * @param {HTMLElement} container - Container with time display
     * @param {string} apiUrl - API endpoint for time data
     */
    async fetchAndUpdateTime(container, apiUrl = '/api/time') {
        try {
            const response = await fetch(apiUrl);
            const data = await response.json();
            this.updateTime(container, data.time);
        } catch (error) {
            console.error('Error fetching time:', error);
        }
    }

    /**
     * Start automatic time updates
     * @param {HTMLElement} container - Container with time display
     * @param {number} interval - Update interval in milliseconds
     * @param {string} apiUrl - API endpoint for time data
     * @returns {object} - Object with stop method
     */
    startTimeUpdates(container, interval = 1000, apiUrl = '/api/time') {
        // Calculate when blank moment should occur (30% of animation duration)
        const blankMomentDelay = this.flipDuration * 0.30; // 120ms at 400ms duration
        
        // Start animation this many ms before the second change
        const animationLeadTime = blankMomentDelay;
        
        let intervalId = null;
        
        // Initial update
        this.fetchAndUpdateTime(container, apiUrl);
        
        // Sync with system clock
        const now = new Date();
        const msUntilNextSecond = 1000 - now.getMilliseconds();
        
        // Schedule first synced update to start before the second changes
        // so blank moment aligns with the actual second tick
        const triggerTime = msUntilNextSecond - animationLeadTime;
        
        setTimeout(() => {
            this.fetchAndUpdateTime(container, apiUrl);
            
            // Set up interval that triggers slightly before each second
            intervalId = setInterval(() => {
                this.fetchAndUpdateTime(container, apiUrl);
            }, interval);
        }, triggerTime > 0 ? triggerTime : 0);
        
        // Return interval ID for stopping
        return {
            _intervalId: intervalId,
            stop: function() {
                if (this._intervalId) {
                    clearInterval(this._intervalId);
                }
            }
        };
    }

    /**
     * Stop automatic updates
     * @param {object|number} updater - Updater object from startTimeUpdates or interval ID
     */
    stopUpdates(updater) {
        if (updater && typeof updater.stop === 'function') {
            updater.stop();
        } else if (typeof updater === 'number') {
            clearInterval(updater);
        }
    }

    /**
     * Create custom text display
     * @param {string} text - Text to display
     * @param {string} label - Optional label below the text
     * @returns {HTMLElement} - Complete text display element
     */
    createTextDisplay(text, label = '') {
        const group = document.createElement('div');
        group.className = 'flip-group';
        
        const row = document.createElement('div');
        row.className = 'flip-row';
        
        for (let char of text.toUpperCase()) {
            row.appendChild(this.createFlipChar(char));
        }
        
        group.appendChild(row);
        
        if (label) {
            const labelElement = document.createElement('div');
            labelElement.className = 'flip-label';
            labelElement.textContent = label;
            group.appendChild(labelElement);
        }
        
        return group;
    }

    /**
     * Update custom text display
     * @param {HTMLElement} container - Container with flip characters
     * @param {string} newText - New text to display
     */
    updateTextDisplay(container, newText) {
        const digitElements = container.querySelectorAll('.flip-char');
        this.updateRow(Array.from(digitElements), newText.toUpperCase());
    }
}

// Global instance for easy access
window.FlipBoard = FlipBoard;
