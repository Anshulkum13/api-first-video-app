# API-First Video App

A React Native thin-client application powered by a Flask & MongoDB backend.

## 🏗️ Architecture
- **Mobile:** React Native (Expo) - Pure UI layer with zero business logic.
- **Backend:** Flask - Handles JWT Auth, Bcrypt hashing, and YouTube URL masking.
- **Database:** MongoDB (Local Compass) - Stores user profiles and video metadata.

## 🚀 Quick Start

### 1. Backend Setup
```bash
cd backend
python -m venv venv
source venv/bin/activate  # venv\Scripts\activate on Windows
pip install -r requirements.txt
python seed.py            # Important: Populates local MongoDB
python run.py