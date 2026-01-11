/**
 * Mini Chatbot Frontend
 * Vanilla JavaScript implementation
 * Handles API communication and UI interactions
 */

// Configuration
const CONFIG = {
    API_URL: 'http://localhost:5000/api/chat',
    BEARER_TOKEN: 'your-secret-token-12345',
    MAX_RETRIES: 3,
    TIMEOUT: 5000, // 5 seconds
};

// DOM Elements
let chatMessages;
let messageInput;
let chatForm;
let sendButton;
let typingIndicator;
let toast;

// State
let isProcessing = false;

/**
 * Initialize the application
 */
function init() {
    // Get DOM elements
    chatMessages = document.getElementById('chatMessages');
    messageInput = document.getElementById('messageInput');
    chatForm = document.getElementById('chatForm');
    sendButton = document.getElementById('sendButton');
    typingIndicator = document.getElementById('typingIndicator');
    toast = document.getElementById('toast');

    // Event listeners
    chatForm.addEventListener('submit', handleSubmit);
    messageInput.addEventListener('input', handleInput);

    // Focus input on load
    messageInput.focus();

    console.log('✓ Chatbot initialized');
}

/**
 * Handle form submission
 */
async function handleSubmit(event) {
    event.preventDefault();

    // Get message
    const message = messageInput.value.trim();

    // Validate
    if (!message) {
        return;
    }

    if (isProcessing) {
        showToast('Please wait for the current message to be processed', 'error');
        return;
    }

    // Clear input
    messageInput.value = '';

    // Add user message to chat
    addMessage(message, 'user');

    // Process message
    await processMessage(message);
}

/**
 * Handle input changes
 */
function handleInput() {
    // Could add character counter or validation here
}

/**
 * Process user message through API
 */
async function processMessage(message) {
    isProcessing = true;
    updateSendButton(true);
    showTypingIndicator();

    try {
        // Send to API with timeout
        const response = await sendToAPI(message);

        // Hide typing indicator
        hideTypingIndicator();

        // Add bot response to chat
        if (response.success) {
            addMessage(response.response, 'bot', {
                intent: response.intent,
                confidence: response.confidence
            });
        } else {
            // Handle error response
            addMessage(
                'Sorry, I encountered an error. Please try again.',
                'bot'
            );
            showToast(response.error || 'Unknown error', 'error');
        }

    } catch (error) {
        hideTypingIndicator();
        addMessage(
            'Sorry, I\'m having trouble connecting. Please check if the server is running and try again.',
            'bot'
        );
        showToast(error.message, 'error');
        console.error('Error processing message:', error);
    } finally {
        isProcessing = false;
        updateSendButton(false);
        messageInput.focus();
    }
}

/**
 * Send message to API
 */
async function sendToAPI(message) {
    const controller = new AbortController();
    const timeoutId = setTimeout(() => controller.abort(), CONFIG.TIMEOUT);

    try {
        const response = await fetch(CONFIG.API_URL, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
                'Authorization': `Bearer ${CONFIG.BEARER_TOKEN}`
            },
            body: JSON.stringify({ message }),
            signal: controller.signal
        });

        clearTimeout(timeoutId);

        // Check if response is JSON
        const contentType = response.headers.get('content-type');
        if (!contentType || !contentType.includes('application/json')) {
            throw new Error('Server returned non-JSON response');
        }

        const data = await response.json();

        // Check HTTP status
        if (!response.ok) {
            throw new Error(data.error || `HTTP ${response.status}: ${response.statusText}`);
        }

        return data;

    } catch (error) {
        clearTimeout(timeoutId);

        if (error.name === 'AbortError') {
            throw new Error('Request timeout - server took too long to respond');
        }

        throw error;
    }
}

/**
 * Add message to chat
 */
function addMessage(text, sender, metadata = {}) {
    // Create message element
    const messageDiv = document.createElement('div');
    messageDiv.className = `message ${sender}-message`;

    // Create avatar
    const avatar = document.createElement('div');
    avatar.className = 'message-avatar';
    avatar.textContent = sender === 'user' ? '👤' : '🤖';

    // Create content container
    const contentDiv = document.createElement('div');
    contentDiv.className = 'message-content';

    // Create message text
    const textP = document.createElement('p');
    textP.textContent = text;

    // Sanitize text content (prevent XSS)
    textP.textContent = sanitizeText(text);

    // Create timestamp
    const timeSpan = document.createElement('span');
    timeSpan.className = 'message-time';
    timeSpan.textContent = getCurrentTime();

    // Add metadata if available (for debugging)
    if (metadata.intent && metadata.confidence !== undefined) {
        timeSpan.textContent += ` • ${metadata.intent} (${(metadata.confidence * 100).toFixed(0)}%)`;
    }

    // Assemble message
    contentDiv.appendChild(textP);
    contentDiv.appendChild(timeSpan);
    messageDiv.appendChild(avatar);
    messageDiv.appendChild(contentDiv);

    // Add to chat
    chatMessages.appendChild(messageDiv);

    // Scroll to bottom
    scrollToBottom();
}

/**
 * Show typing indicator
 */
function showTypingIndicator() {
    typingIndicator.style.display = 'flex';
    scrollToBottom();
}

/**
 * Hide typing indicator
 */
function hideTypingIndicator() {
    typingIndicator.style.display = 'none';
}

/**
 * Update send button state
 */
function updateSendButton(disabled) {
    sendButton.disabled = disabled;
}

/**
 * Show toast notification
 */
function showToast(message, type = 'error') {
    toast.textContent = message;
    toast.className = `toast ${type} show`;

    setTimeout(() => {
        toast.className = 'toast';
    }, 3000);
}

/**
 * Scroll chat to bottom
 */
function scrollToBottom() {
    // Use setTimeout to ensure DOM has updated
    setTimeout(() => {
        chatMessages.scrollTop = chatMessages.scrollHeight;
    }, 100);
}

/**
 * Get current time formatted
 */
function getCurrentTime() {
    const now = new Date();
    const hours = now.getHours().toString().padStart(2, '0');
    const minutes = now.getMinutes().toString().padStart(2, '0');
    return `${hours}:${minutes}`;
}

/**
 * Sanitize text to prevent XSS
 */
function sanitizeText(text) {
    // Create a temporary div to use browser's built-in sanitization
    const temp = document.createElement('div');
    temp.textContent = text;
    return temp.textContent;
}

/**
 * Check API health (optional)
 */
async function checkAPIHealth() {
    try {
        const response = await fetch('http://localhost:5000/api/health', {
            method: 'GET',
            headers: {
                'Content-Type': 'application/json'
            }
        });

        if (response.ok) {
            const data = await response.json();
            console.log('✓ API Health:', data);
            return true;
        } else {
            console.warn('⚠ API Health Check Failed');
            return false;
        }
    } catch (error) {
        console.error('✗ API not reachable:', error.message);
        showToast('Warning: Cannot connect to chatbot API. Make sure the server is running.', 'error');
        return false;
    }
}

// Initialize when DOM is ready
if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
} else {
    init();
}

// Check API health on load
window.addEventListener('load', () => {
    setTimeout(checkAPIHealth, 500);
});

// Handle connection errors gracefully
window.addEventListener('online', () => {
    showToast('Connection restored', 'success');
});

window.addEventListener('offline', () => {
    showToast('You are offline', 'error');
});

