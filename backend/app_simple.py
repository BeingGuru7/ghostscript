from flask import Flask, request, jsonify
from flask_cors import CORS
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address
import jwt
import datetime
import os
from functools import wraps
from utils.obfuscator import CodeObfuscator
from utils.multi_converter import MultiLanguageConverter
from utils.style_fixer import StyleFixer

app = Flask(__name__)
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'dev-secret-key-change-in-production')
CORS(app)

# Rate limiting
limiter = Limiter(
    app=app,
    key_func=get_remote_address,
    default_limits=["100 per hour"],
    storage_uri="memory://"
)

# In-memory storage (replaces MongoDB)
users_db = {}  # email -> {email, password, name}
snippets_db = {}  # user_email -> [snippets]

# Initialize utilities
obfuscator = CodeObfuscator()
converter = MultiLanguageConverter()
style_fixer = StyleFixer()

# Auth decorator
def token_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        token = request.headers.get('Authorization')
        
        if not token:
            return jsonify({'error': 'Token is missing'}), 401
        
        try:
            if token.startswith('Bearer '):
                token = token[7:]
            data = jwt.decode(token, app.config['SECRET_KEY'], algorithms=["HS256"])
            current_user = users_db.get(data['email'])
            if not current_user:
                return jsonify({'error': 'User not found'}), 401
        except jwt.ExpiredSignatureError:
            return jsonify({'error': 'Token has expired'}), 401
        except jwt.InvalidTokenError:
            return jsonify({'error': 'Invalid token'}), 401
        
        return f(current_user, *args, **kwargs)
    
    return decorated

# Authentication endpoints
@app.route('/api/auth/register', methods=['POST'])
def register():
    try:
        data = request.get_json()
        email = data.get('email')
        password = data.get('password')
        name = data.get('name', '')
        
        if not email or not password:
            return jsonify({'error': 'Email and password required'}), 400
        
        if email in users_db:
            return jsonify({'error': 'Email already registered'}), 400
        
        # Store user (in production, hash the password!)
        users_db[email] = {
            'email': email,
            'password': password,  # WARNING: Not hashed in this simple version!
            'name': name,
            'created_at': datetime.datetime.utcnow().isoformat()
        }
        
        snippets_db[email] = []
        
        token = jwt.encode({
            'email': email,
            'exp': datetime.datetime.utcnow() + datetime.timedelta(days=30)
        }, app.config['SECRET_KEY'], algorithm="HS256")
        
        return jsonify({
            'message': 'Registration successful',
            'token': token,
            'user': {'email': email, 'name': name}
        }), 201
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/auth/login', methods=['POST'])
def login():
    try:
        data = request.get_json()
        email = data.get('email')
        password = data.get('password')
        
        if not email or not password:
            return jsonify({'error': 'Email and password required'}), 400
        
        user = users_db.get(email)
        
        if not user or user['password'] != password:
            return jsonify({'error': 'Invalid credentials'}), 401
        
        token = jwt.encode({
            'email': email,
            'exp': datetime.datetime.utcnow() + datetime.timedelta(days=30)
        }, app.config['SECRET_KEY'], algorithm="HS256")
        
        return jsonify({
            'message': 'Login successful',
            'token': token,
            'user': {'email': email, 'name': user.get('name', '')}
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# Code transformation endpoints
@app.route('/api/obfuscate', methods=['POST'])
@limiter.limit("5 per minute")
@token_required
def obfuscate_code(current_user):
    try:
        data = request.get_json()
        code = data.get('code')
        language = data.get('language', 'python')
        
        if not code:
            return jsonify({'error': 'Code is required'}), 400
        
        result = obfuscator.obfuscate(code, language)
        
        # Save to history
        snippet = {
            'type': 'obfuscate',
            'language': language,
            'original_code': code,
            'transformed_code': result['obfuscated'],
            'metadata': {
                'changes': result['changes'],
                'similarity_score': result['similarity_score']
            },
            'created_at': datetime.datetime.utcnow().isoformat()
        }
        snippets_db[current_user['email']].append(snippet)
        
        return jsonify(result), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/convert', methods=['POST'])
@limiter.limit("5 per minute")
@token_required
def convert_code(current_user):
    try:
        data = request.get_json()
        code = data.get('code')
        from_lang = data.get('from', 'python').lower()
        to_lang = data.get('to', 'java').lower()
        
        if not code:
            return jsonify({'error': 'Code is required'}), 400
        
        # Use multi-language converter
        result = converter.convert(code, from_lang, to_lang)
        
        # Check for conversion errors
        if 'error' in result and not result.get('converted'):
            return jsonify(result), 400
        
        # Save to history
        snippet = {
            'type': 'convert',
            'language': f"{from_lang}→{to_lang}",
            'original_code': code,
            'transformed_code': result['converted'],
            'metadata': {
                'test_cases': result.get('test_cases', []),
                'from_language': from_lang,
                'to_language': to_lang
            },
            'created_at': datetime.datetime.utcnow().isoformat()
        }
        snippets_db[current_user['email']].append(snippet)
        
        return jsonify(result), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/fix-style', methods=['POST'])
@limiter.limit("5 per minute")
@token_required
def fix_style(current_user):
    try:
        data = request.get_json()
        code = data.get('code')
        language = data.get('language', 'python')
        
        if not code:
            return jsonify({'error': 'Code is required'}), 400
        
        result = style_fixer.fix(code, language)
        
        # Save to history
        snippet = {
            'type': 'fix-style',
            'language': language,
            'original_code': code,
            'transformed_code': result['fixed'],
            'metadata': {
                'issues': result['issues']
            },
            'created_at': datetime.datetime.utcnow().isoformat()
        }
        snippets_db[current_user['email']].append(snippet)
        
        return jsonify(result), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/languages', methods=['GET'])
def get_supported_languages():
    """Get list of supported programming languages"""
    return jsonify({
        'languages': [
            {'code': 'python', 'name': 'Python', 'icon': '🐍'},
            {'code': 'java', 'name': 'Java', 'icon': '☕'},
            {'code': 'javascript', 'name': 'JavaScript', 'icon': '📜'},
            {'code': 'cpp', 'name': 'C++', 'icon': '⚡'},
            {'code': 'csharp', 'name': 'C#', 'icon': '#️⃣'},
            {'code': 'go', 'name': 'Go', 'icon': '🐹'},
            {'code': 'ruby', 'name': 'Ruby', 'icon': '💎'},
            {'code': 'php', 'name': 'PHP', 'icon': '🐘'}
        ]
    }), 200

@app.route('/api/history', methods=['GET'])
@token_required
def get_history(current_user):
    try:
        limit = int(request.args.get('limit', 50))
        skip = int(request.args.get('skip', 0))
        
        user_snippets = snippets_db.get(current_user['email'], [])
        snippets = user_snippets[skip:skip+limit]
        
        return jsonify({
            'snippets': snippets,
            'total': len(user_snippets)
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/health', methods=['GET'])
def health_check():
    return jsonify({
        'status': 'healthy',
        'timestamp': datetime.datetime.utcnow().isoformat(),
        'mode': 'in-memory (no MongoDB)'
    }), 200

if __name__ == '__main__':
    print("=" * 60)
    print("🚀 GhostScript Backend Starting (Simplified Mode)")
    print("=" * 60)
    print("📝 Note: Using in-memory storage (no MongoDB required)")
    print("⚠️  Data will be lost when server restarts")
    print("")
    print("✅ Server running on: http://localhost:5000")
    print("🌐 Frontend should run on: http://localhost:3000")
    print("=" * 60)
    
    app.run(debug=True, host='0.0.0.0', port=5000)
