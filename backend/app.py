from flask import Flask, request, jsonify
from flask_cors import CORS
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address
from pymongo import MongoClient
from werkzeug.security import generate_password_hash, check_password_hash
import jwt
import datetime
import os
from functools import wraps
from utils.obfuscator import CodeObfuscator
from utils.converter import PythonToJavaConverter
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

# MongoDB connection
MONGO_URI = os.getenv('MONGO_URI', 'mongodb://localhost:27017/')
client = MongoClient(MONGO_URI)
db = client['ghostscript']
users_collection = db['users']
snippets_collection = db['snippets']

# Create indexes
users_collection.create_index("email", unique=True)
snippets_collection.create_index([("user_id", 1), ("created_at", -1)])

# Initialize utilities
obfuscator = CodeObfuscator()
converter = PythonToJavaConverter()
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
            current_user = users_collection.find_one({'email': data['email']})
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
        
        if users_collection.find_one({'email': email}):
            return jsonify({'error': 'Email already registered'}), 400
        
        hashed_password = generate_password_hash(password)
        
        user = {
            'email': email,
            'password': hashed_password,
            'name': name,
            'created_at': datetime.datetime.utcnow()
        }
        
        users_collection.insert_one(user)
        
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
        
        user = users_collection.find_one({'email': email})
        
        if not user or not check_password_hash(user['password'], password):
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
            'user_id': str(current_user['_id']),
            'type': 'obfuscate',
            'language': language,
            'original_code': code,
            'transformed_code': result['obfuscated'],
            'metadata': {
                'changes': result['changes'],
                'similarity_score': result['similarity_score']
            },
            'created_at': datetime.datetime.utcnow()
        }
        snippets_collection.insert_one(snippet)
        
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
        from_lang = data.get('from', 'python')
        to_lang = data.get('to', 'java')
        
        if not code:
            return jsonify({'error': 'Code is required'}), 400
        
        if from_lang != 'python' or to_lang != 'java':
            return jsonify({'error': 'Only Python to Java conversion supported'}), 400
        
        result = converter.convert(code)
        
        # Save to history
        snippet = {
            'user_id': str(current_user['_id']),
            'type': 'convert',
            'language': f"{from_lang}→{to_lang}",
            'original_code': code,
            'transformed_code': result['converted'],
            'metadata': {
                'test_cases': result.get('test_cases', [])
            },
            'created_at': datetime.datetime.utcnow()
        }
        snippets_collection.insert_one(snippet)
        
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
            'user_id': str(current_user['_id']),
            'type': 'fix-style',
            'language': language,
            'original_code': code,
            'transformed_code': result['fixed'],
            'metadata': {
                'issues': result['issues']
            },
            'created_at': datetime.datetime.utcnow()
        }
        snippets_collection.insert_one(snippet)
        
        return jsonify(result), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/history', methods=['GET'])
@token_required
def get_history(current_user):
    try:
        limit = int(request.args.get('limit', 50))
        skip = int(request.args.get('skip', 0))
        
        snippets = list(snippets_collection.find(
            {'user_id': str(current_user['_id'])},
            {'_id': 0}
        ).sort('created_at', -1).skip(skip).limit(limit))
        
        return jsonify({
            'snippets': snippets,
            'total': snippets_collection.count_documents({'user_id': str(current_user['_id'])})
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/health', methods=['GET'])
def health_check():
    return jsonify({
        'status': 'healthy',
        'timestamp': datetime.datetime.utcnow().isoformat()
    }), 200

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
