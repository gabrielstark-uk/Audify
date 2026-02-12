# Running the Audify Application

This guide shows you how to run the Audify AI application.

## Prerequisites

- Python 3.8 or higher
- Node.js 18 or higher
- npm

## Quick Start

### Option 1: Using the Run Script (Recommended)

The simplest way to run both backend and frontend:

```bash
./run_app.sh
```

This will start:
- Backend API server on http://localhost:5000
- Frontend React app on http://localhost:3000

Press `Ctrl+C` to stop both servers.

### Option 2: Manual Start

#### Start Backend Server

```bash
# Simple backend (minimal dependencies)
python simple_backend.py
```

Or for the full backend (requires more dependencies):
```bash
cd backend
python app.py
```

The backend will start on http://localhost:5000

#### Start Frontend

```bash
cd frontend/react
npm run dev
```

The frontend will start on http://localhost:3000 (or port 5001 if 3000 is busy)

## Testing the Application

Once both servers are running:

1. **Backend API**: http://localhost:5000/api/health
2. **Frontend UI**: http://localhost:3000 (or the port shown in the terminal)

## Development

### Backend Development

The backend is built with Flask. Core dependencies:
- Flask
- Flask-CORS
- NumPy
- SciPy
- soundfile

### Frontend Development

The frontend is built with React and Vite. To modify:

```bash
cd frontend/react
npm run dev  # Development server with hot reload
npm run build  # Production build
```

## Troubleshooting

### Port Already in Use

If port 5000 is in use, the frontend will automatically try port 5001.

### Backend Won't Start

Try the simple backend first:
```bash
python simple_backend.py
```

This uses minimal dependencies and will help identify if the issue is with dependencies.

### Frontend Dependencies Missing

Install dependencies:
```bash
cd frontend/react
npm install
```

### Python Dependencies Missing

Install core dependencies:
```bash
pip install flask flask-cors numpy scipy soundfile
```

## Architecture

- **Backend**: Flask REST API (Python)
- **Frontend**: React + Vite (JavaScript)
- **Audio Processing**: NumPy + SciPy
- **Database**: SQLite (for persistence)

## Features

- Voice enhancement and detection
- Audio file conversion
- Speaker recognition
- Audio transcription
- Spatial audio processing
- Real-time monitoring
