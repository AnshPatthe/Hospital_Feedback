## 🚀 Quick Start

### Prerequisites

- Python 3.11
- Node.js 16+
- MongoDB Atlas account
- NVIDIA GPU (6GB+ VRAM) for AI Worker
- CUDA 11.8+

---

## 📦 Setup (Local)

### 1. Clone and Configure

```bash
# Clone the repository
git clone https://github.com/your-username/hospital-feedback-system.git
cd hospital-feedback-system

# Copy environment template and configure
cp .env.example .env

# Edit .env file with your credentials:
# - MONGODB_URL: Your MongoDB Atlas connection string
# - EMAIL_USER: Your Gmail address
# - EMAIL_PASSWORD: Your Gmail App Password (see below)
# - APP_URL: Your machine's network IP (e.g., http://192.168.1.100:3000)
```

### 2. Get Gmail App Password (Required for Email)
1. Go to [Google Account Security](https://myaccount.google.com/security)
2. Enable 2-Step Verification (if not already enabled)
3. Go to [App Passwords](https://myaccount.google.com/apppasswords)
4. Select "Mail" and "Windows Computer"
5. Copy the 16-character password to `EMAIL_PASSWORD` in `.env`

### 3. Get MongoDB Connection String
1. Go to [MongoDB Atlas](https://www.mongodb.com/cloud/atlas)
2. Create a cluster (free tier available)
3. Click "Connect" → "Drivers"
4. Copy the connection string: `mongodb+srv://username:password@...`
5. Replace username, password, and add to `MONGODB_URL` in `.env`

### 4. First Login
- Email: `superadmin@hospital.com` (default from `.env`)
- Password: `SuperAdmin@123` (default from `.env`)
- ⚠️ Change these credentials immediately in production!

## 💻 Local Setup

### 1. Create shared venv

```bash
python -m venv .venv
```

### 2. Install backend + worker dependencies

```bash
.venv\Scripts\python.exe -m pip install -r backend\requirements.txt
.venv\Scripts\python.exe -m pip install -r ai_worker\requirements.txt
```

### 3. Install PyTorch (CUDA)

```bash
.venv\Scripts\python.exe -m pip install torch==2.1.0 torchvision==0.16.0 torchaudio==2.1.0 --index-url https://download.pytorch.org/whl/cu121
```

### 4. Backend Setup

```bash
.venv\Scripts\python.exe -m uvicorn backend.main:app --reload --host 0.0.0.0 --port 8000
```

**API Documentation:** http://localhost:8000/docs

### 5. Frontend Setup (New Terminal)

```bash
cd frontend

# Install dependencies
npm install

# Start development server
npm start
```

**Dashboard:** http://localhost:3000

### 6. AI Worker Setup (Optional - New Terminal)

```bash
cd ai_worker

# Run worker
.venv\Scripts\python.exe ai_worker\worker.py
```

---

## 🔧 Configuration Guide

### Backend (.env)

```env
# MongoDB Connection
MONGODB_URL=mongodb+srv://username:password@cluster.mongodb.net/?retryWrites=true&w=majority
DATABASE_NAME=hospital_feedback

# API Settings
API_HOST=0.0.0.0
API_PORT=8000
API_RELOAD=true
```

### Frontend (.env)

```env
REACT_APP_API_URL=http://localhost:8000
```

### AI Worker (.env)

```env
# Backend URL for polling
BACKEND_URL=http://localhost:8000

# Processing settings
POLLING_INTERVAL=5           # seconds between polls
BATCH_SIZE=10                # feedback items per batch

# GPU configuration
# CUDA_VISIBLE_DEVICES=0     # Uncomment to specify GPU
```

---


##  Workflows

### Workflow 1: Patient Submits Feedback
1. Patient scans QR code in-hospital
2. Opens Google Form (auto-detected language)
3. Fills out feedback
4. Submits form
5. Google Apps Script trigger fires
6. Webhook sends to FastAPI backend
7. Backend stores in MongoDB (status: "pending")
8. Dashboard shows in "Pending" count

**Time to completion:** <2 seconds

### Workflow 2: AI Processing
1. AI Worker polls `/api/feedback/pending` every 5 seconds
2. Retrieves 10 pending items
3. XLM-RoBERTa analyzes each item
4. Worker updates MongoDB with emotion + confidence
5. Backend reflects status change to "processed"
6. Dashboard updates emotion distribution in real-time

**Time to completion:** ~20-50 seconds per batch

### Workflow 3: Admin Reviews Dashboard
1. Admin opens React dashboard (http://localhost:3000)
2. Dashboard automatically polls backend (5-second interval)
3. Admin sees:
   - Total/processed/pending counts
   - Emotion distribution
   - Department-wise trends
   - Recent feedback items
   - 30-day trend chart
4. Identifies Emergency Department has high frustration
5. Takes action to improve wait times

---

## 📚 Additional Resources

- **FastAPI Documentation:** https://fastapi.tiangolo.com/
- **Motor (Async MongoDB):** https://motor.readthedocs.io/
- **React Documentation:** https://react.dev/
- **XLM-RoBERTa Sentiment:** https://huggingface.co/cardiffnlp/twitter-xlm-roberta-base-sentiment
- **MongoDB Atlas:** https://www.mongodb.com/cloud/atlas
- **Google Apps Script Docs:** https://developers.google.com/apps-script

---