const keyboardLayout = [
    ['ё', '1', '2', '3', '4', '5', '6', '7', '8', '9', '0', '-', '=', 'Backspace'],
    ['Tab', 'й', 'ц', 'у', 'к', 'е', 'н', 'г', 'ш', 'щ', 'з', 'х', 'ъ', '\\'],
    ['CapsLock', 'ф', 'ы', 'в', 'а', 'п', 'р', 'о', 'л', 'д', 'ж', 'э', 'Enter'],
    ['Shift', 'я', 'ч', 'с', 'м', 'и', 'т', 'ь', 'б', 'ю', '.', 'Shift'],
    ['Ctrl', 'Win', 'Alt', ' ', 'Alt', 'Win', 'Menu', 'Ctrl']
];

const fingerZones = {
    'pinky_left': ['я', 'ф', 'й', 'ё', '1', 'Tab', 'CapsLock', 'Shift', 'Ctrl'],
    'ring_left': ['ч', 'ы', 'ц', '2'],
    'middle_left': ['с', 'в', 'у', '3'],
    'index_left': ['м', 'и', 'а', 'п', 'к', 'е', '4', '5'],
    'index_right': ['т', 'ь', 'р', 'о', 'н', 'г', '6', '7'],
    'middle_right': ['б', 'л', 'ш', '8'],
    'ring_right': ['ю', 'д', 'щ', '9'],
    'pinky_right': ['.', 'ж', 'э', 'з', 'х', 'ъ', '0', '-', '=', '\\', 'Enter', 'Shift', 'Backspace']
};

const fingerColors = {
    'pinky_left': '#A0522D',
    'ring_left': '#B8860B',
    'middle_left': '#9ACD32',
    'index_left': '#5F9EA0',
    'index_right': '#6495ED',
    'middle_right': '#9370DB',
    'ring_right': '#CD5C5C',
    'pinky_right': '#DAA520'
};

const fingerNames = {
    'pinky_left': 'Левый мизинец',
    'ring_left': 'Левый безымянный',
    'middle_left': 'Левый средний',
    'index_left': 'Левый указательный',
    'index_right': 'Правый указательный',
    'middle_right': 'Правый средний',
    'ring_right': 'Правый безымянный',
    'pinky_right': 'Правый мизинец'
};

class KeyboardVisualizer {
    constructor() {
        this.currentChar = '';
        this.nextChar = '';
    }

    setNextChar(char) {
        this.nextChar = char.toLowerCase();
        this.highlightKey();
    }

    highlightKey() {
        document.querySelectorAll('.key').forEach(key => {
            key.classList.remove('highlight');
            key.classList.remove('next-highlight');
        });

        if (this.nextChar) {
            const nextKey = document.querySelector(`.key[data-key="${this.nextChar}"]`);
            if (nextKey) {
                nextKey.classList.add('next-highlight');
                const wrapper = document.querySelector('.keyboard-wrapper');
                if (wrapper) {
                    const keyOffset = nextKey.offsetLeft -
                                      wrapper.clientWidth / 2 +
                                      nextKey.clientWidth / 2;
                    wrapper.scrollTo({ left: keyOffset, behavior: 'smooth' });
                }
            }
        }
    }

    checkKeyPress(pressedKey, expectedKey) {
        const pressed = pressedKey.toLowerCase();
        const expected = expectedKey.toLowerCase();

        const keyElement = document.querySelector(`.key[data-key="${pressed}"]`);
        if (keyElement) {
            if (pressed === expected) {
                keyElement.classList.add('correct');
                setTimeout(() => {
                    keyElement.classList.remove('correct');
                }, 200);
                return true;
            } else {
                keyElement.classList.add('incorrect');
                setTimeout(() => {
                    keyElement.classList.remove('incorrect');
                }, 300);
                return false;
            }
        }
        return false;
    }
}

function createKeyboard() {
    const keyboardContainer = document.getElementById('keyboard');
    if (!keyboardContainer) return;

    keyboardContainer.innerHTML = '';

    keyboardLayout.forEach(row => {
        const rowDiv = document.createElement('div');
        rowDiv.className = 'keyboard-row';

        row.forEach(key => {
            const keyDiv = document.createElement('div');
            keyDiv.className = 'key';
            keyDiv.textContent = key;
            keyDiv.setAttribute('data-key', key.toLowerCase());

            let fingerZone = null;
            for (const [zone, keys] of Object.entries(fingerZones)) {
                if (keys.includes(key.toLowerCase())) {
                    fingerZone = zone;
                    break;
                }
            }

            if (fingerZone && fingerColors[fingerZone]) {
                keyDiv.style.backgroundColor = fingerColors[fingerZone];
                keyDiv.style.setProperty('--finger-color', fingerColors[fingerZone]);
                keyDiv.classList.add('finger-colored');
            } else {
                keyDiv.style.backgroundColor = '#4a4a4a';
            }

            // Особые клавиши
            if (key === 'Backspace') keyDiv.classList.add('special-key');
            if (key === 'Enter') keyDiv.classList.add('special-key');
            if (key === 'Shift') keyDiv.classList.add('special-key');
            if (key === 'Tab') keyDiv.classList.add('special-key');
            if (key === 'CapsLock') keyDiv.classList.add('special-key');
            if (key === ' ') keyDiv.classList.add('space-key');
            if (key === 'Ctrl' || key === 'Alt' || key === 'Win') keyDiv.classList.add('modifier-key');

            rowDiv.appendChild(keyDiv);
        });

        keyboardContainer.appendChild(rowDiv);
    });

    const wrapper = document.querySelector('.keyboard-wrapper');
    if (wrapper) {
        wrapper.scrollLeft = (wrapper.scrollWidth - wrapper.clientWidth) / 2;
    }
}

function addFingerLegend() {
    const legendContainer = document.getElementById('finger-legend');
    if (!legendContainer) return;

    legendContainer.innerHTML = '';

    const title = document.createElement('h3');
    title.innerHTML = 'Соответствие цветов и пальцев';
    legendContainer.appendChild(title);

    const table = document.createElement('table');
    table.className = 'finger-table';

    const thead = document.createElement('thead');
    thead.innerHTML = `
        <tr>
            <th>Левая рука</th>
            <th>Правая рука</th>
        </tr>
    `;
    table.appendChild(thead);

    const tbody = document.createElement('tbody');

    const leftFingers = [
        { zone: 'pinky_left', name: 'Мизинец' },
        { zone: 'ring_left', name: 'Безымянный' },
        { zone: 'middle_left', name: 'Средний' },
        { zone: 'index_left', name: 'Указательный' }
    ];

    const rightFingers = [
        { zone: 'index_right', name: 'Указательный' },
        { zone: 'middle_right', name: 'Средний' },
        { zone: 'ring_right', name: 'Безымянный' },
        { zone: 'pinky_right', name: 'Мизинец' }
    ];

    const maxRows = Math.max(leftFingers.length, rightFingers.length);
    for (let i = 0; i < maxRows; i++) {
        const row = document.createElement('tr');

        const leftCell = document.createElement('td');
        if (leftFingers[i]) {
            const zone = leftFingers[i].zone;
            const color = fingerColors[zone];
            leftCell.innerHTML = `
                <div class="legend-item">
                    <div class="legend-color" style="background: ${color};"></div>
                    <div class="legend-info">
                        <strong>${leftFingers[i].name}</strong>
                    </div>
                </div>
            `;
        } else {
            leftCell.innerHTML = '';
        }

        const rightCell = document.createElement('td');
        if (rightFingers[i]) {
            const zone = rightFingers[i].zone;
            const color = fingerColors[zone];
            rightCell.innerHTML = `
                <div class="legend-item">
                    <div class="legend-color" style="background: ${color};"></div>
                    <div class="legend-info">
                        <strong>${rightFingers[i].name}</strong>
                    </div>
                </div>
            `;
        } else {
            rightCell.innerHTML = '';
        }

        row.appendChild(leftCell);
        row.appendChild(rightCell);
        tbody.appendChild(row);
    }

    table.appendChild(tbody);
    legendContainer.appendChild(table);
}

document.addEventListener('DOMContentLoaded', () => {
    createKeyboard();
    addFingerLegend();

    const typingArea = document.querySelector('.practice-textarea');
    if (typingArea) {
        const originalTextElement = document.querySelector('.text-to-type');
        if (originalTextElement) {
            const originalText = originalTextElement.textContent;
            let currentIndex = 0;

            typingArea.addEventListener('input', function (e) {
                const typed = this.value;
                currentIndex = typed.length;
                const nextChar = originalText[currentIndex];
                if (window.keyboardVisualizer) {
                    window.keyboardVisualizer.setNextChar(nextChar || '');
                }
            });

            typingArea.addEventListener('keydown', function (e) {
                if (window.keyboardVisualizer && currentIndex < originalText.length) {
                    const expectedChar = originalText[currentIndex];
                    if (e.key.length === 1 || e.key === 'Backspace' || e.key === 'Enter') {
                        window.keyboardVisualizer.checkKeyPress(e.key, expectedChar);
                    }
                }
            });
        }
    }
});

window.keyboardVisualizer = new KeyboardVisualizer();
window.createKeyboard = createKeyboard;
window.addFingerLegend = addFingerLegend;
