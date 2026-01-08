# 🚀 Deploy GhostScript to GitHub & Vercel

## Step 1: Push to GitHub

### Initialize Git Repository
```bash
cd D:\webideas\Ghost_Script\codemorph

# Initialize git if not already done
git init

# Add all files
git add .

# Create first commit
git commit -m "Initial commit: GhostScript - AI Code Transformer"
```

### Create GitHub Repository
1. Go to [GitHub](https://github.com/new)
2. Create a new repository named `ghostscript`
3. **Do NOT** initialize with README, .gitignore, or license (we already have them)
4. Click "Create repository"

### Push to GitHub
```bash
# Add GitHub remote (replace YOUR_USERNAME with your GitHub username)
git remote add origin https://github.com/YOUR_USERNAME/ghostscript.git

# Push to GitHub
git branch -M main
git push -u origin main
```

---

## Step 2: Deploy to Vercel

### Option A: Deploy via Vercel Dashboard (Recommended)

1. **Sign up/Login to Vercel**
   - Go to [vercel.com](https://vercel.com)
   - Sign up with GitHub

2. **Import Project**
   - Click "Add New Project"
   - Select your `ghostscript` repository
   - Click "Import"

3. **Configure Project**
   - **Framework Preset**: Other
   - **Root Directory**: `./`
   - **Build Command**: Leave default or use:
     ```
     cd frontend && npm install && npm run build
     ```
   - **Output Directory**: `frontend/dist`

4. **Environment Variables**
   Add these in Vercel dashboard:
   - `SECRET_KEY` = (generate a random string, e.g., `openssl rand -hex 32`)
   - `FLASK_ENV` = `production`

5. **Deploy**
   - Click "Deploy"
   - Wait for deployment to complete (2-3 minutes)

### Option B: Deploy via Vercel CLI

```bash
# Install Vercel CLI
npm i -g vercel

# Login to Vercel
vercel login

# Deploy
vercel

# Follow the prompts:
# - Link to existing project? N
# - Project name: ghostscript
# - Directory: ./
# - Want to override settings? N

# For production deployment
vercel --prod
```

---

## Step 3: Configure Backend for Vercel

Since Vercel uses serverless functions, you need to adjust the backend:

### Create `api/index.py` (Vercel Serverless Function)

```bash
mkdir -p api
```

Create `api/index.py`:
```python
from backend.app_simple import app

# Vercel serverless handler
def handler(request):
    return app(request.environ, request.start_response)
```

---

## Step 4: Post-Deployment Setup

### Update Frontend API URL
Edit `frontend/src/services/api.js`:
```javascript
const API_BASE_URL = import.meta.env.PROD 
  ? 'https://your-vercel-app.vercel.app/api' 
  : 'http://localhost:5000/api';
```

### Test Your Deployment
1. Visit your Vercel URL (e.g., `https://ghostscript.vercel.app`)
2. Register a new account
3. Test code transformation features:
   - Obfuscation
   - Multi-language conversion
   - Style fixing

---

## 🔒 Security Considerations

### Set Environment Variables in Vercel:
```
SECRET_KEY=<your-secure-random-key>
FLASK_ENV=production
```

### Generate Secure Key:
```bash
# On Linux/Mac
openssl rand -hex 32

# On Windows PowerShell
[Convert]::ToBase64String((1..32 | ForEach-Object { Get-Random -Maximum 256 }))
```

---

## 📝 Continuous Deployment

Once connected, every push to `main` branch will:
1. Automatically trigger a new deployment
2. Build and deploy your app
3. Update your live site

```bash
# Make changes
git add .
git commit -m "Update feature X"
git push origin main

# Vercel automatically deploys!
```

---

## 🐛 Troubleshooting

### Frontend not connecting to backend?
- Check CORS settings in `app_simple.py`
- Verify `VITE_API_URL` in Vercel environment variables

### Build fails?
- Check build logs in Vercel dashboard
- Ensure `package.json` has correct build script
- Verify Python dependencies in `requirements.txt`

### Database issues?
- Consider upgrading to MongoDB Atlas (free tier)
- Update `MONGO_URI` environment variable in Vercel

---

## 🎉 You're Live!

Your GhostScript app is now:
- ✅ Version controlled on GitHub
- ✅ Auto-deployed on Vercel
- ✅ Accessible worldwide at `https://your-app.vercel.app`

Share your app and start transforming code! 🚀
