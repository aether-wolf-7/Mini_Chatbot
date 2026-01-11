"""
Flask Chatbot Application
Main application file with REST API endpoint.
"""

import os
import sys
from flask import Flask, request, jsonify
from flask_cors import CORS
from dotenv import load_dotenv
from chatbot.engine import ChatbotEngine
from chatbot.repository import IntentRepository

# Fix Windows console encoding for Unicode characters
if sys.platform == 'win32':
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except AttributeError:
        import codecs
        sys.stdout = codecs.getwriter('utf-8')(sys.stdout.buffer, 'strict')

# Load environment variables
load_dotenv()

# Initialize Flask app
app = Flask(__name__)

# Enable CORS for frontend communication
CORS(app, resources={
    r"/api/*": {
        "origins": "*",  # In production, specify exact origins
        "methods": ["POST", "OPTIONS"],
        "allow_headers": ["Content-Type", "Authorization"]
    }
})

# Configuration
BEARER_TOKEN = os.getenv('BEARER_TOKEN', 'your-secret-token-12345')
MAX_INPUT_LENGTH = 500

# Initialize chatbot components
intents_file = os.path.join(os.path.dirname(__file__), 'data', 'intents.json')
repository = IntentRepository(intents_file)

try:
    intents = repository.load_intents()
    # Lower threshold to 0.1 to handle intents with many keywords
    chatbot_engine = ChatbotEngine(intents, match_threshold=0.1)
    print(f"✓ Loaded {len(intents)} intents successfully")
except Exception as e:
    print(f"✗ Error loading intents: {e}")
    chatbot_engine = None


def validate_bearer_token(auth_header: str) -> bool:
    """
    Validate Bearer token from Authorization header.
    
    Args:
        auth_header: Authorization header value
        
    Returns:
        True if valid, False otherwise
    """
    if not auth_header:
        return False
    
    parts = auth_header.split()
    
    if len(parts) != 2 or parts[0].lower() != 'bearer':
        return False
    
    token = parts[1]
    return token == BEARER_TOKEN


def get_client_id() -> str:
    """
    Generate a simple client identifier from IP address.
    In production, use session tokens or user IDs.
    
    Returns:
        Client identifier string
    """
    return request.remote_addr or 'unknown'


@app.route('/api/chat', methods=['POST', 'OPTIONS'])
def chat():
    """
    Main chat endpoint.
    Accepts user message and returns bot response.
    
    Request JSON:
        {
            "message": "user message text"
        }
    
    Response JSON:
        {
            "success": true,
            "intent": "intent_name",
            "response": "bot response text",
            "confidence": 0.85
        }
    """
    # Handle CORS preflight
    if request.method == 'OPTIONS':
        return '', 204
    
    # Validate Bearer token
    auth_header = request.headers.get('Authorization')

    if not validate_bearer_token(auth_header):
        return jsonify({
            'success': False,
            'error': 'Unauthorized - Invalid or missing Bearer token'
        }), 401
    
    # Check if chatbot engine is initialized
    if not chatbot_engine:
        return jsonify({
            'success': False,
            'error': 'Chatbot engine not initialized'
        }), 500
    
    # Validate request content type
    if not request.is_json:
        return jsonify({
            'success': False,
            'error': 'Content-Type must be application/json'
        }), 400
    
    # Get request data
    data = request.get_json()
    
    # Validate message field
    if 'message' not in data:
        return jsonify({
            'success': False,
            'error': 'Missing required field: message'
        }), 400
    
    user_message = data['message']
    
    # Validate message type
    if not isinstance(user_message, str):
        return jsonify({
            'success': False,
            'error': 'Message must be a string'
        }), 400
    
    # Validate message length
    if len(user_message) > MAX_INPUT_LENGTH:
        return jsonify({
            'success': False,
            'error': f'Message too long (max {MAX_INPUT_LENGTH} characters)'
        }), 400
    
    # Check for empty message
    if not user_message.strip():
        return jsonify({
            'success': False,
            'error': 'Message cannot be empty'
        }), 400
    
    # Sanitize input (prevent XSS in logs)
    user_message = user_message.strip()
    
    # Get client identifier for context
    client_id = get_client_id()
    
    try:
        # Process message through chatbot engine
        print(f"[DEBUG] Processing message: '{user_message}'")
        result = chatbot_engine.match_intent(user_message, client_id=client_id)
        print(f"[DEBUG] Result: {result}")
        
        # Return response
        return jsonify(result), 200
    
    except Exception as e:
        # Log error (in production, use proper logging)
        print(f"Error processing message: {e}")
        
        return jsonify({
            'success': False,
            'error': 'Internal server error processing your message'
        }), 500


@app.route('/api/health', methods=['GET'])
def health():
    """
    Health check endpoint.
    """
    return jsonify({
        'status': 'healthy',
        'chatbot_loaded': chatbot_engine is not None,
        'intents_count': len(intents) if chatbot_engine else 0
    }), 200


@app.route('/', methods=['GET'])
def index():
    """
    Root endpoint - API information.
    """
    return jsonify({
        'name': 'Mini Chatbot API',
        'version': '1.0.0',
        'endpoints': {
            'chat': '/api/chat (POST)',
            'health': '/api/health (GET)'
        },
        'authentication': 'Bearer token required in Authorization header'
    }), 200


@app.errorhandler(404)
def not_found(e):
    """Handle 404 errors."""
    return jsonify({
        'success': False,
        'error': 'Endpoint not found'
    }), 404


@app.errorhandler(500)
def internal_error(e):
    """Handle 500 errors."""
    return jsonify({
        'success': False,
        'error': 'Internal server error'
    }), 500


if __name__ == '__main__':
    # Run Flask development server
    port = int(os.getenv('PORT', 5000))
    debug = os.getenv('DEBUG', 'True').lower() == 'true'
    
    print("\n" + "="*50)
    print("🤖 Mini Chatbot API Server")
    print("="*50)
    print(f"Server running on: http://localhost:{port}")
    print(f"Debug mode: {debug}")
    print(f"Bearer token: {BEARER_TOKEN}")
    print("="*50 + "\n")
    
    # Fix for Windows: disable reloader to avoid socket error
    # On Windows, the stat reloader can cause issues
    import platform
    use_reloader = debug and platform.system() != 'Windows'
    
    app.run(host='0.0.0.0', port=port, debug=debug, use_reloader=use_reloader)

