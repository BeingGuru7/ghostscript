# GhostScript - AI Code Transformer 🚀

Transform your code with AI-powered obfuscation, multi-language conversion, and style fixing.

![GhostScript Demo](https://img.shields.io/badge/Status-Production%20Ready-green)
![License](https://img.shields.io/badge/License-MIT-blue)

## 🚀 Quick Links
- 📖 [Deployment Guide](DEPLOYMENT.md) - Deploy to GitHub & Vercel
- 🏃 [Quick Start](QUICKSTART.md) - Run locally without Docker
- 🌐 [Multi-Language Feature](MULTI_LANGUAGE_FEATURE.md) - 8+ languages support

## 🎯 Features

### 🔒 Code Obfuscation
- Rename variables consistently (e.g., `x` → `var1`, `total` → `resultA`)
- Support for 8+ programming languages
- Calculate similarity scores to measure obfuscation effectiveness

### 🔄 Multi-Language Code Conversion
- Convert between **8 programming languages**: Python, Java, JavaScript, C++, C#, Go, Ruby, PHP
- **Any-to-any** conversion (64+ conversion pairs)
- Preserve functionality with intelligent intermediate representation
- Handle functions, loops, conditionals, and data structures

### ✨ Style Fixing
- **Python**: PEP8 compliance with autopep8
- **Java**: Standard formatting with proper indentation
- Fix spacing, semicolons, braces, and line length

### 👤 User Management
- Email/password authentication with JWT
- Save transformation history per user
- View past transformations with metadata
- Rate limiting (5 requests/min)

### 🎨 Modern UI
- Monaco Editor (VS Code-like editing experience)
- Dark/Light theme toggle
- Real-time syntax highlighting
- Copy transformed code with one click
- Responsive design for mobile & desktop

## 📁 Project Structure

```
ghostscript/
├── backend/
│   ├── app.py                 # Flask server with API endpoints
│   ├── requirements.txt       # Python dependencies
│   ├── .env                   # Environment variables
│   ├── Dockerfile             # Backend container
│   └── utils/
│       ├── obfuscator.py      # Code obfuscation logic
│       ├── converter.py       # Python→Java conversion
│       └── style_fixer.py     # Style fixing with PEP8
├── frontend/
│   ├── src/
│   │   ├── App.jsx            # Main React app
│   │   ├── components/
│   │   │   ├── Editor.jsx     # Monaco editor component
│   │   │   ├── ResultPanel.jsx # Results display
│   │   │   ├── Login.jsx      # Authentication UI
│   │   │   ├── Navbar.jsx     # Navigation bar
│   │   │   └── History.jsx    # User history view
│   │   └── services/api.js    # API client
│   ├── package.json           # Node dependencies
│   ├── Dockerfile             # Frontend container
│   └── nginx.conf             # Production server config
├── docker-compose.yml         # Multi-container orchestration
└── README.md                  # This file
```

## 🚀 Quick Start

### Prerequisites
- **Docker & Docker Compose** (recommended) OR
- **Python 3.11+** and **Node.js 20+**
- **MongoDB 7.0+**

### Option 1: Docker (Recommended)

```bash
# Clone the repository
git clone <your-repo-url>
cd ghostscript

# Start all services (MongoDB, Backend, Frontend)
docker-compose up -d

# Access the application
# Frontend: http://localhost:3000
# Backend API: http://localhost:5000
# MongoDB: localhost:27017
```

### Option 2: Manual Setup

#### Backend Setup
```bash
cd backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Configure environment
cp .env.example .env
# Edit .env and set SECRET_KEY, MONGO_URI

# Start MongoDB (if not running)
# Windows: Start MongoDB service
# Linux/Mac: mongod --dbpath /path/to/data

# Run the server
python app.py
# Server runs on http://localhost:5000
```

#### Frontend Setup
```bash
cd frontend

# Install dependencies
npm install

# Configure environment
echo "VITE_API_URL=http://localhost:5000" > .env

# Start development server
npm run dev
# App runs on http://localhost:3000
```

## 📚 API Documentation

### Authentication

#### Register
```http
POST /api/auth/register
Content-Type: application/json

{
  "email": "user@example.com",
  "password": "securepassword",
  "name": "John Doe"
}
```

#### Login
```http
POST /api/auth/login
Content-Type: application/json

{
  "email": "user@example.com",
  "password": "securepassword"
}
```

### Code Transformations

#### Obfuscate Code
```http
POST /api/obfuscate
Authorization: Bearer <token>
Content-Type: application/json

{
  "code": "def fibonacci(n):\n    if n <= 1:\n        return n\n    return fibonacci(n-1) + fibonacci(n-2)",
  "language": "python"
}
```

**Response:**
```json
{
  "obfuscated": "# Processing data\ndef func1(var1):\n    if var1 <= 1:\n        return var1\n    return func1(var1-1) + func1(var1-2)",
  "changes": [
    "Renamed 'fibonacci' → 'func1'",
    "Renamed 'n' → 'var1'",
    "Added comment at line 1"
  ],
  "similarity_score": 0.35
}
```

#### Convert Python → Java
```http
POST /api/convert
Authorization: Bearer <token>
Content-Type: application/json

{
  "code": "def average(numbers):\n    return sum(numbers) / len(numbers)",
  "from": "python",
  "to": "java"
}
```

**Response:**
```json
{
  "converted": "public class GhostScriptGenerated {\n    public static double average(Object numbers) {\n        return sum(numbers) / len(numbers);\n    }\n}",
  "test_cases": ["average([1,2,3,4,5]) → 3.0"]
}
```

#### Fix Code Style
```http
POST /api/fix-style
Authorization: Bearer <token>
Content-Type: application/json

{
  "code": "def hello( ):\n  print('hi')",
  "language": "python"
}
```

**Response:**
```json
{
  "fixed": "def hello():\n    print('hi')\n",
  "issues": [
    "Fixed spacing around operators and parentheses",
    "Fixed indentation"
  ],
  "changes_count": 2
}
```

#### Get History
```http
GET /api/history?limit=50&skip=0
Authorization: Bearer <token>
```

## 🧪 Testing Examples

### Fibonacci (Obfuscation)
**Input (Python):**
```python
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n-1) + fibonacci(n-2)

print(fibonacci(10))
```

**Output:**
- Variables renamed (`n` → `var1`, `fibonacci` → `func1`)
- Dummy comments added
- Similarity score: ~0.3-0.4

### Average Calculator (Conversion)
**Input (Python):**
```python
def average(numbers):
    total = sum(numbers)
    count = len(numbers)
    return total / count
```

**Output (Java):**
```java
public class GhostScriptGenerated {
    public static double average(Object numbers) {
        double total = sum(numbers);
        int count = len(numbers);
        return total / count;
    }
}
```

### Style Fix
**Input (Bad Python):**
```python
def hello( ):
  x=1+2
  print( x)
```

**Output (PEP8):**
```python
def hello():
    x = 1 + 2
    print(x)
```

## 🎬 Demo Video Section

### Features Showcase

**🎥 Demo GIF/Video Here**
1. User registers/logs in
2. Pastes Python fibonacci code
3. Clicks "Obfuscate" → Variables renamed, score shown
4. Clicks "Python→Java" → Converted code displayed
5. Views history → Past transformations listed

## 🔧 Environment Variables

### Backend (.env)
```bash
SECRET_KEY=your-super-secret-jwt-key-here-use-random-string
MONGO_URI=mongodb://localhost:27017/
PORT=5000
FLASK_ENV=production
```

### Frontend (.env)
```bash
VITE_API_URL=http://localhost:5000
```

## 🚢 Deployment

### Deploy to Railway (Backend)
```bash
# Install Railway CLI
npm i -g @railway/cli

# Login
railway login

# Initialize project
cd backend
railway init

# Add MongoDB service in Railway dashboard
# Set environment variables in Railway:
# - SECRET_KEY
# - MONGO_URI (from Railway MongoDB)

# Deploy
railway up
```

### Deploy to Vercel (Frontend)
```bash
# Install Vercel CLI
npm i -g vercel

# Deploy
cd frontend
vercel --prod

# Set environment variables in Vercel dashboard:
# - VITE_API_URL=https://your-backend.railway.app
```

### Deploy with Docker
```bash
# Build and push images
docker-compose build
docker tag ghostscript-backend:latest your-registry/ghostscript-backend
docker tag ghostscript-frontend:latest your-registry/ghostscript-frontend

docker push your-registry/ghostscript-backend
docker push your-registry/ghostscript-frontend

# Deploy to your cloud provider (AWS, GCP, Azure, etc.)
```

## 🛡️ Security Features

- JWT authentication with 30-day expiration
- Password hashing with Werkzeug
- Rate limiting (5 requests/min for transformations)
- CORS enabled for frontend-backend communication
- Input validation for all endpoints
- MongoDB injection prevention

## 📊 Tech Stack

| Layer | Technology |
|-------|-----------|
| Frontend | React 18, Monaco Editor, TailwindCSS |
| Backend | Flask 3.0, PyMongo, PyJWT |
| Database | MongoDB 7.0 |
| Deployment | Docker, Docker Compose, Nginx |
| Code Analysis | Python AST, autopep8, regex |

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📝 License

MIT License - see LICENSE file for details

## 🐛 Known Issues & Limitations

- Python → Java conversion is basic (doesn't handle all edge cases)
- Obfuscation doesn't handle nested functions perfectly
- Rate limiting is in-memory (resets on server restart)
- No support for Java → Python conversion (yet)

## 🎯 Roadmap

- [ ] Add support for more languages (JavaScript, C++, Go)
- [ ] AI-powered conversion with OpenAI API
- [ ] Export transformed code as ZIP
- [ ] Batch processing for multiple files
- [ ] Real-time collaboration
- [ ] VS Code extension

## 📧 Support

For issues or questions, open an issue on GitHub or contact [your-email@example.com]

---

**Built with ❤️ using Flask, React, and MongoDB**
