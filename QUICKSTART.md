# Quick Start Guide

## Recommended: With Virtual Environment

### Windows (PowerShell)

```powershell
# 1. Navigate to backend folder
cd backend

# 2. Create virtual environment (first time only)
python -m venv venv

# 3. Activate virtual environment
.\venv\Scripts\Activate.ps1

# 4. Install dependencies
pip install -r requirements.txt

# 5. Run the server
python app.py
```

### macOS/Linux

```bash
# 1. Navigate to backend folder
cd backend

# 2. Create virtual environment (first time only)
python3 -m venv venv

# 3. Activate virtual environment
source venv/bin/activate

# 4. Install dependencies
pip install -r requirements.txt

# 5. Run the server
python app.py
```

### Expected Output

```
✓ Loaded 14 intents successfully

==================================================
Mini Chatbot API Server
==================================================
Server running on: http://localhost:5000
Debug mode: False  (or True on non-Windows)
Bearer token: your-secret-token-12345
==================================================

 * Serving Flask app 'app'
 * Debug mode: off
WARNING: This is a development server...
 * Running on all addresses (0.0.0.0)
 * Running on http://127.0.0.1:5000
```

---

## Open the Frontend

1. Navigate to the `frontend` folder
2. **Double-click `index.html`** to open in your default browser
   - Or right-click → Open with → Chrome/Firefox/Edge
3. You should see the chatbot interface with "Hello! I'm your virtual assistant..."
4. **Start chatting!**

**Note**: Make sure the backend server is running first!

## Try These Questions

- "Hello"
- "What are your hours?"
- "Where are you located?"
- "Tell me about your services"
- "How much does it cost?"
- "Do you offer technical support?"
- "What's your return policy?"
- "Thank you"

## Configuration

### Default Settings

| Setting | Default Value | Where to Change |
|---------|---------------|-----------------|
| Port | `5000` | `backend/app.py` or `.env` |
| Bearer Token | `your-secret-token-12345` | `backend/app.py` (line 28) |
| Debug Mode | `True` (off on Windows) | `backend/app.py` or `.env` |

### To Change Settings

Create `backend/.env` file:
```env
PORT=5000
DEBUG=True
BEARER_TOKEN=your-secret-token-12345
```

**Important**: If you change the Bearer Token, update it in **both**:
- `backend/app.py` (or `.env`)
- `frontend/script.js` (line 8)

---

## Troubleshooting

### Windows-Specific Issues

**Problem**: `Activate.ps1 cannot be loaded` (execution policy error)  
**Solution**: 
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

**Problem**: Unicode/encoding errors with `✓` or `✗` characters  
**Solution**: **Already fixed!** The app now auto-configures UTF-8 encoding on Windows.

**Problem**: `OSError: [WinError 10038] socket error`  
**Solution**: **Already fixed!** Auto-reloader is disabled on Windows to prevent this.

### General Issues

**Problem**: "Module not found" error  
**Solution**: 
1. Make sure virtual environment is activated (look for `(venv)` prefix)
2. Run `pip install -r requirements.txt` inside the activated venv

**Problem**: Frontend can't connect to backend  
**Solution**: 
1. Check backend server is running on port 5000
2. Look for "Server running on: http://localhost:5000" message
3. Test with: `curl http://localhost:5000/api/health`

**Problem**: "Unauthorized" error in browser console  
**Solution**: Verify Bearer token matches in both `backend/app.py` and `frontend/script.js`  
Default: `your-secret-token-12345`

**Problem**: Port 5000 already in use  
**Solution** (Windows):
```powershell
# Find process using port 5000
netstat -ano | findstr :5000

# Kill the process (replace <PID> with actual number)
taskkill /PID <PID> /F
```

---

## Additional Documentation

- **[README.md](README.md)** - Comprehensive project documentation
- **[SETUP_GUIDE.md](SETUP_GUIDE.md)** - Detailed virtual environment setup
- **[WINDOWS_FIXES.md](WINDOWS_FIXES.md)** - Windows compatibility fixes explained

---

## Daily Workflow

**Every time you want to work on the project:**

1. Open terminal in `backend` folder
2. Activate virtual environment:
   - Windows: `.\venv\Scripts\Activate.ps1`
   - macOS/Linux: `source venv/bin/activate`
3. Run server: `python app.py`
4. Open `frontend/index.html` in browser

**To stop:**
- Press `CTRL+C` in terminal
- Type `deactivate` to exit virtual environment

---

## Verify Everything is Working

### 1. Check Backend Health

Open browser or use curl:
```
http://localhost:5000/api/health
```

Expected response:
```json
{
  "status": "healthy",
  "chatbot_loaded": true,
  "intents_count": 14
}
```

### 2. Test Chat Endpoint

Using PowerShell:
```powershell
$headers = @{
    "Content-Type" = "application/json"
    "Authorization" = "Bearer your-secret-token-12345"
}
$body = @{
    message = "Hello"
} | ConvertTo-Json

Invoke-RestMethod -Uri "http://localhost:5000/api/chat" -Method POST -Headers $headers -Body $body
```

Expected response:
```json
{
  "success": true,
  "intent": "Greeting",
  "response": "Hello! Welcome to our chatbot...",
  "confidence": 0.85
}
```

### 3. Test Frontend

1. Open `frontend/index.html` in browser
2. Open browser console (F12)
3. Should see: `✓ Chatbot initialized`
4. Type "Hello" and send
5. Should receive greeting response

---

## Ready for Interview!

Your chatbot is now fully functional with:
- Virtual environment setup
- Windows compatibility fixes applied
- 14 intents loaded and working
- Clean, explainable code
- Professional documentation

**Good luck with your technical evaluation!**

