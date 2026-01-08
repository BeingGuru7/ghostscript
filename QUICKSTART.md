# GhostScript - Quick Start Guide (No Docker/MongoDB)

## ✅ What's Installed
- Python 3.13.3 ✓
- Node.js 22.15.0 ✓
- Backend dependencies ✓
- Frontend dependencies ✓

## 🚀 Two Options to Run

### Option A: With MongoDB (Full Features)

1. **Install MongoDB:**
   - Download: https://www.mongodb.com/try/download/community
   - Or use MongoDB Atlas (cloud): https://www.mongodb.com/cloud/atlas/register

2. **Update backend/.env:**
   ```
   MONGO_URI=mongodb://localhost:27017/
   ```

3. **Start services in 2 terminals:**

   **Terminal 1 - Backend:**
   ```powershell
   cd D:\webideas\Ghost_Script\codemorph\backend
   .\venv\Scripts\Activate.ps1
   python app.py
   ```

   **Terminal 2 - Frontend:**
   ```powershell
   cd D:\webideas\Ghost_Script\codemorph\frontend
   npm run dev
   ```

### Option B: Simplified (No MongoDB Required) ⚡

**I'll create a simplified version that works immediately:**

**Terminal 1 - Backend:**
```powershell
cd D:\webideas\Ghost_Script\codemorph\backend
.\venv\Scripts\Activate.ps1
python app_simple.py
```

**Terminal 2 - Frontend:**
```powershell
cd D:\webideas\Ghost_Script\codemorph\frontend
npm run dev
```

Access: **http://localhost:3000**

## 📝 Notes
- Option B uses in-memory storage (no database needed)
- Option B doesn't save history between restarts
- For production, use Option A with MongoDB
