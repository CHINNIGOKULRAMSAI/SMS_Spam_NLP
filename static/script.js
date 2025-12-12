// Get DOM elements
const classifyForm = document.getElementById('classifyForm');
const messageInput = document.getElementById('messageInput');
const spinner = document.getElementById('spinner');
const resultContainer = document.getElementById('resultContainer');
const errorContainer = document.getElementById('errorContainer');
const resultCard = document.getElementById('resultCard');

// Form submission handler
classifyForm.addEventListener('submit', async (e) => {
    e.preventDefault();
    await classifyMessage();
});

// Classify message function
async function classifyMessage() {
    const message = messageInput.value.trim();

    if (!message) {
        showError('Please enter a message to classify');
        return;
    }

    // Show loading state
    showSpinner(true);
    clearResults();

    try {
        const response = await fetch('/predict', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ text: message }),
        });

        if (!response.ok) {
            throw new Error('Failed to classify message');
        }

        const data = await response.json();
        displayResult(data, message);
    } catch (error) {
        console.error('Error:', error);
        showError('An error occurred while classifying the message. Please try again.');
    } finally {
        showSpinner(false);
    }
}

// Display result function
function displayResult(data, originalMessage) {
    const label = data.label || 'Unknown';
    const confidence = data.confidence || 0;

    // Convert confidence to percentage
    const confidencePercent = Math.round(confidence * 100);

    // Update result display
    document.getElementById('labelValue').textContent = label;
    document.getElementById('confidencePercent').textContent = `${confidencePercent}%`;
    document.getElementById('messageDisplay').textContent = originalMessage;

    // Update confidence bar
    const confidenceFill = document.getElementById('confidenceFill');
    confidenceFill.style.width = `${confidencePercent}%`;

    // Update card styling based on label
    if (label.toLowerCase() === 'spam') {
        resultCard.classList.add('spam');
    } else {
        resultCard.classList.remove('spam');
    }

    // Show result container
    resultContainer.classList.remove('hidden');
    errorContainer.classList.add('hidden');
}

// Show error function
function showError(message) {
    document.getElementById('errorMessage').textContent = message;
    errorContainer.classList.remove('hidden');
    resultContainer.classList.add('hidden');
}

// Clear results function
function clearResults() {
    messageInput.value = '';
    messageInput.focus();
    resultContainer.classList.add('hidden');
    errorContainer.classList.add('hidden');
}

// Show/hide spinner
function showSpinner(show) {
    const button = document.querySelector('.btn-submit');
    spinner.classList.toggle('hidden', !show);
    button.disabled = show;
}

// Initialize - focus on input
window.addEventListener('load', () => {
    messageInput.focus();
});
