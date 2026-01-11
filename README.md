# Mini Conversational Chatbot

> A rule-based conversational chatbot web application built without AI/NLP frameworks

This project implements a traditional rule-based chatbot using Python Flask backend and vanilla JavaScript frontend. No chatbot frameworks, LLMs, or NLP libraries are used - just pure software engineering.

## Project Overview

**Technical Evaluation Project**  
Built with: Python 3 + Flask, HTML, CSS, Vanilla JavaScript

**Architecture**: Client-Server REST API  
**Approach**: Rule-based intent matching using keyword scoring

## Table of Contents

- [Features](#features)
- [Project Structure](#project-structure)
- [How It Works](#how-it-works)
- [Installation & Setup](#installation--setup)
- [Running the Application](#running-the-application)
- [Testing the Chatbot](#testing-the-chatbot)
- [Adding New Intents](#adding-new-intents)
- [API Documentation](#api-documentation)
- [Security](#security)
- [Limitations](#limitations)
- [Future Improvements](#future-improvements)

## Features

### Backend Features
- RESTful API with Flask
- Bearer token authentication
- CORS support for frontend communication
- Intent-based response system (14 intents included)
- Rule-based keyword matching engine
- Context management per client session
- Input validation and sanitization
- JSON-based intent storage
- Separation of concerns (routes, services, data)

### Frontend Features
- Modern, responsive chat UI
- Real-time typing indicator
- Message history display
- User and bot message distinction
- Error handling and notifications
- Connection status monitoring
- 5-second response timeout
- Mobile-friendly design

## Project Structure

```
.
├── backend/
│   ├── app.py                  # Main Flask application
│   ├── chatbot/
│   │   ├── __init__.py         # Package initialization
│   │   ├── engine.py           # Intent matching engine
│   │   └── repository.py       # Data loading and management
│   ├── data/
│   │   └── intents.json        # Intent definitions (14 intents)
│   ├── requirements.txt        # Python dependencies
│   └── .env.example            # Environment variables template
│
├── frontend/
│   ├── index.html              # Main HTML structure
│   ├── styles.css              # Styling and UI design
│   └── script.js               # JavaScript logic and API client
│
└── README.md                   # This file
```

## How It Works

### Intent Matching Algorithm

The chatbot uses a simple yet effective rule-based matching system:

1. **Text Normalization**
   - Convert to lowercase
   - Remove accents/diacritics
   - Strip punctuation
   - Collapse multiple spaces

2. **Tokenization**
   - Split text into individual words
   - Create searchable tokens

3. **Keyword Matching**
   - Compare input tokens against intent keywords
   - Score each intent based on matches:
     - Exact match: +1.0 points
     - Partial match: +0.5 points
     - Multi-word keyword: +1.0 if all words found in order

4. **Score Normalization**
   - Divide total score by number of keywords
   - Results in 0-1 confidence score

5. **Intent Selection**
   - Select intent with highest score
   - Must exceed threshold (default: 0.3)
   - If no match, return fallback response

### Example Flow

**User Input**: "What are your business hours?"

1. Normalize: "what are your business hours"
2. Tokenize: ["what", "are", "your", "business", "hours"]
3. Match against "Business Hours" intent keywords: ["hours", "open", "close", "when open", "operating hours", "business hours", "schedule", "time"]
4. Matches found: "business" + "hours" = high score
5. Confidence: ~0.8 (80%)
6. Response: "We are open Monday through Friday..."

## Installation & Setup

### Prerequisites

- Python 3.8 or higher
- Modern web browser (Chrome, Firefox, Edge)
- Terminal/Command Prompt

### Backend Setup

1. **Navigate to backend directory**
   ```bash
   cd backend
   ```

2. **Create virtual environment (recommended)**
   ```bash
   # Windows
   python -m venv venv
   venv\Scripts\activate

   # macOS/Linux
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables (optional)**
   ```bash
   # Copy example file
   cp .env.example .env
   
   # Edit .env to customize:
   # - PORT (default: 5000)
   # - DEBUG (default: True)
   # - BEARER_TOKEN (default: your-secret-token-12345)
   ```

## Running the Application

### Start the Backend Server

From the `backend` directory:

```bash
python app.py
```

You should see:
```
==================================================
🤖 Mini Chatbot API Server
==================================================
Server running on: http://localhost:5000
Debug mode: True
Bearer token: your-secret-token-12345
==================================================

✓ Loaded 14 intents successfully
 * Running on all addresses (0.0.0.0)
 * Running on http://127.0.0.1:5000
```

### Open the Frontend

1. Navigate to the `frontend` directory
2. Open `index.html` in your browser:
   - **Option 1**: Double-click `index.html`
   - **Option 2**: Right-click → Open with → Chrome
   - **Option 3**: Drag and drop into browser window

The chatbot interface will load and automatically check API connectivity.

## Testing the Chatbot

### Sample Questions to Try

1. **Greetings**
   - "Hello"
   - "Hi there"
   - "Good morning"

2. **Business Information**
   - "What are your hours?"
   - "Where are you located?"
   - "How can I contact you?"

3. **Services**
   - "What services do you offer?"
   - "Tell me about your products"
   - "Do you provide support?"

4. **Pricing & Sales**
   - "How much does it cost?"
   - "What are your prices?"
   - "Tell me about shipping"

5. **Returns & Support**
   - "What's your return policy?"
   - "I need technical help"
   - "Can I get a refund?"

6. **Other**
   - "Tell me about your company"
   - "Are you hiring?"
   - "Thank you"

### Expected Behavior

- Response time: < 5 seconds
- Typing indicator appears while processing
- Confidence score shown in timestamp (hover)
- Fallback message if intent not understood
- Clean, readable responses

## Adding New Intents

To add new questions/intents, edit `backend/data/intents.json`:

### Intent Structure

```json
{
  "id": "unique_identifier",
  "name": "Human Readable Name",
  "keywords": ["keyword1", "keyword2", "phrase with spaces"],
  "response": "The response text to return when this intent matches."
}
```

### Example: Adding a "Store Locations" Intent

```json
{
  "id": "store_locations",
  "name": "Store Locations",
  "keywords": [
    "stores",
    "locations",
    "branches",
    "offices",
    "where to find",
    "multiple locations"
  ],
  "response": "We have stores in New York, Los Angeles, Chicago, and Houston. Visit our website for a complete list of locations and directions."
}
```

### Best Practices for Keywords

1. **Include variations**: "buy", "purchase", "order"
2. **Add common phrases**: "how to", "where can I"
3. **Consider typos**: "recieve", "receive"
4. **Use 5-10 keywords per intent**
5. **Test with real user inputs**

### After Adding Intents

1. Save `intents.json`
2. Restart the Flask server
3. Test the new intent in the frontend

## API Documentation

### Base URL
```
http://localhost:5000
```

### Endpoints

#### 1. Chat Endpoint

**POST** `/api/chat`

Send a user message and receive chatbot response.

**Headers:**
```
Content-Type: application/json
Authorization: Bearer your-secret-token-12345
```

**Request Body:**
```json
{
  "message": "What are your hours?"
}
```

**Success Response (200):**
```json
{
  "success": true,
  "intent": "Business Hours",
  "response": "We are open Monday through Friday from 9:00 AM to 6:00 PM...",
  "confidence": 0.85
}
```

**Fallback Response (200):**
```json
{
  "success": true,
  "intent": "fallback",
  "response": "I'm sorry, I didn't understand that. I can help you with...",
  "confidence": 0.0
}
```

**Error Responses:**

- **401 Unauthorized**: Invalid or missing Bearer token
- **400 Bad Request**: Invalid request format
- **500 Internal Server Error**: Server-side error

#### 2. Health Check

**GET** `/api/health`

Check if the API is running.

**Response (200):**
```json
{
  "status": "healthy",
  "chatbot_loaded": true,
  "intents_count": 14
}
```

#### 3. Root Endpoint

**GET** `/`

API information.

**Response (200):**
```json
{
  "name": "Mini Chatbot API",
  "version": "1.0.0",
  "endpoints": {
    "chat": "/api/chat (POST)",
    "health": "/api/health (GET)"
  },
  "authentication": "Bearer token required in Authorization header"
}
```

## Security

### Implemented Security Measures

1. **Authentication**
   - Bearer token required for all chat requests
   - Token validation on every request
   - Configurable via environment variables

2. **Input Validation**
   - Maximum message length: 500 characters
   - Type checking (must be string)
   - Empty message rejection
   - JSON format validation

3. **XSS Prevention**
   - Frontend sanitizes all text content
   - Backend validates input types
   - No HTML rendering in responses

4. **CORS Configuration**
   - Restricted to specific origins (configurable)
   - Limited HTTP methods
   - Controlled headers

5. **Error Handling**
   - Generic error messages (no stack traces exposed)
   - Proper HTTP status codes
   - Request timeout limits

### Production Recommendations

**This implementation is for evaluation purposes. For production:**

- Use HTTPS/TLS encryption
- Implement rate limiting
- Add request logging
- Use a production WSGI server (Gunicorn, uWSGI)
- Store tokens in secure vault
- Add input length limits
- Implement CSRF protection
- Use database instead of in-memory storage
- Add monitoring and alerting

## Limitations

### Current Limitations

1. **Pattern Matching**
   - Cannot understand complex sentences
   - No semantic understanding
   - Order of words matters less than presence
   - Struggles with negations ("not", "don't")

2. **Context**
   - Very basic context storage (in-memory)
   - No conversation history
   - Cannot handle multi-turn dialogues
   - Context lost on server restart

3. **Scalability**
   - In-memory storage (not suitable for production)
   - No session management
   - No database persistence
   - Single-threaded Flask development server

4. **Language**
   - English only
   - No spell correction
   - Limited to predefined intents
   - Cannot learn from interactions

5. **Responses**
   - Static responses only
   - No personalization
   - Cannot provide dynamic information
   - Limited to text responses

### When This Approach Works Well

- FAQ bots  
- Information lookup  
- Simple command systems  
- Structured queries  
- Small domain (< 50 intents)

### When This Approach Falls Short

- Complex conversations  
- Open-ended questions  
- Ambiguous queries  
- Emotional intelligence  
- Large knowledge bases

## Future Improvements

### Short-term Enhancements

1. **Better Matching**
   - Add synonym support
   - Implement stemming (without NLTK)
   - Handle common typos
   - Add phrase detection

2. **Enhanced Context**
   - Store conversation history
   - Multi-turn dialogue support
   - User preference tracking
   - Session management

3. **UI/UX**
   - Message editing
   - Quick reply buttons
   - Rich media support (images, links)
   - Voice input/output

4. **Admin Panel**
   - Intent management interface
   - Analytics dashboard
   - User feedback collection
   - A/B testing support

### Long-term Enhancements

1. **Advanced Features**
   - Multi-language support
   - Sentiment analysis
   - Entity extraction
   - Dynamic responses with templates

2. **Infrastructure**
   - Database integration (PostgreSQL)
   - Caching layer (Redis)
   - Message queue (RabbitMQ)
   - Horizontal scaling

3. **AI Integration** (if requirements change)
   - Hybrid approach: rules + ML
   - Intent classification model
   - Response generation
   - Continuous learning

4. **Enterprise Features**
   - SSO authentication
   - Audit logging
   - Multi-tenancy
   - API versioning

## License

This project is created for technical evaluation purposes.

## Author

Technical Evaluation Candidate

---

**Built using Python, Flask, and Vanilla JavaScript**

