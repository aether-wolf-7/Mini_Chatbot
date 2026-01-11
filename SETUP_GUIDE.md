# Setup Guide - Virtual Environment

## Setting Up Python Virtual Environment

### Why Use a Virtual Environment?

A virtual environment (venv) isolates your project dependencies from your system Python installation, preventing version conflicts and ensuring reproducibility.

### Windows Setup (Step-by-Step)

#### 1. Open PowerShell/Terminal in the project directory
```powershell
cd D:\@@@@test@@@@\c
```

#### 2. Navigate to the backend folder
```powershell
cd backend
```

#### 3. Create the virtual environment
```powershell
python -m venv venv
```

This creates a `venv` folder containing the isolated Python environment.

#### 4. Activate the virtual environment
```powershell
.\venv\Scripts\Activate.ps1
```

**Note**: If you get an execution policy error, run:
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

You'll see `(venv)` prefix in your terminal when activated:
```
(venv) PS D:\@@@@test@@@@\c\backend>
```

#### 5. Install dependencies
```powershell
pip install -r requirements.txt
```

#### 6. Run the server
```powershell
python app.py
```

You should see:
```
✓ Loaded 14 intents successfully
==================================================
Mini Chatbot API Server
==================================================
Server running on: http://localhost:5000
Bearer token: your-secret-token-12345
==================================================
```

### macOS/Linux Setup

```bash
cd backend

# Create virtual environment
python3 -m venv venv

# Activate it
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run server
python app.py
```

## Daily Usage

### Activate Virtual Environment (Every Time)

**Windows:**
```powershell
cd backend
.\venv\Scripts\Activate.ps1
python app.py
```

**macOS/Linux:**
```bash
cd backend
source venv/bin/activate
python app.py
```

### Deactivate Virtual Environment

When you're done:
```
deactivate
```

## Managing Dependencies

### Adding New Packages

```powershell
# Activate venv first
pip install package-name

# Update requirements.txt
pip freeze > requirements.txt
```

### Updating Packages

```powershell
pip install --upgrade package-name
pip freeze > requirements.txt
```

## Troubleshooting

### Issue: "Activate.ps1 cannot be loaded"

**Solution**: Run PowerShell as Administrator:
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### Issue: Unicode/Encoding Errors on Windows

**Fixed!** The app.py now automatically configures UTF-8 encoding for Windows.

### Issue: Flask Reloader Socket Error on Windows

**Fixed!** The app.py now disables the reloader on Windows to prevent:
```
OSError: [WinError 10038] An operation was attempted on something that is not a socket
```

### Issue: Port Already in Use

**Solution**: 
```powershell
# Find process using port 5000
netstat -ano | findstr :5000

# Kill the process (replace PID with actual process ID)
taskkill /PID <PID> /F
```

Or change the port in `.env`:
```
PORT=5001
```

## Verification Checklist

- [ ] Virtual environment created (`venv` folder exists)
- [ ] Virtual environment activated (see `(venv)` prefix)
- [ ] Dependencies installed (no errors)
- [ ] Server starts successfully
- [ ] Can access http://localhost:5000
- [ ] Frontend can connect to backend

## Quick Reference

| Action | Windows Command | macOS/Linux Command |
|--------|----------------|---------------------|
| Create venv | `python -m venv venv` | `python3 -m venv venv` |
| Activate | `.\venv\Scripts\Activate.ps1` | `source venv/bin/activate` |
| Deactivate | `deactivate` | `deactivate` |
| Install deps | `pip install -r requirements.txt` | `pip install -r requirements.txt` |
| Run server | `python app.py` | `python app.py` |

## .gitignore Note

The `venv/` folder is already excluded in `.gitignore`, so it won't be committed to version control. Each developer should create their own virtual environment.

## Interview Tip

When explaining this project in an interview, mention:

> "I set up a Python virtual environment to isolate dependencies and ensure the project is reproducible across different systems. This is a best practice in Python development."

---

**Current Status**: Virtual environment configured and working!

Server is running at: **http://localhost:5000**

