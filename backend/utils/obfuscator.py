import ast
import random
import string
import re
from difflib import SequenceMatcher

class CodeObfuscator:
    """
    Obfuscates Python/Java code by renaming variables, reordering statements,
    and adding comments while preserving functionality.
    """
    
    def __init__(self):
        self.var_counter = 0
        self.func_counter = 0
        self.mapping = {}
        
    def obfuscate(self, code, language='python'):
        """Main obfuscation entry point"""
        if language.lower() == 'python':
            return self._obfuscate_python(code)
        elif language.lower() == 'java':
            return self._obfuscate_java(code)
        else:
            return {
                'obfuscated': code,
                'changes': ['Unsupported language'],
                'similarity_score': 1.0
            }
    
    def _obfuscate_python(self, code):
        """Obfuscate Python code"""
        changes = []
        
        try:
            # Parse the code
            tree = ast.parse(code)
            
            # Extract variable names
            variables = self._extract_variables(tree)
            
            # Create mapping
            self.mapping = {}
            for var in variables:
                if not var.startswith('_') and var not in ['self', 'cls']:
                    new_name = self._generate_var_name()
                    self.mapping[var] = new_name
                    changes.append(f"Renamed '{var}' → '{new_name}'")
            
            # Apply transformations
            obfuscated = code
            
            # Rename variables (sorted by length descending to avoid partial replacements)
            for old, new in sorted(self.mapping.items(), key=lambda x: -len(x[0])):
                # Use word boundaries to avoid partial replacements
                obfuscated = re.sub(r'\b' + re.escape(old) + r'\b', new, obfuscated)
            
            # Add dummy comments
            lines = obfuscated.split('\n')
            dummy_comments = [
                '# Processing data',
                '# Optimization step',
                '# Calculate result',
                '# Initialize variables',
                '# Perform operation'
            ]
            
            for i in range(min(3, len(lines))):
                if lines[i].strip() and not lines[i].strip().startswith('#'):
                    lines[i] = f"{random.choice(dummy_comments)}\n{lines[i]}"
                    changes.append(f"Added comment at line {i+1}")
            
            obfuscated = '\n'.join(lines)
            
            # Calculate similarity
            similarity = SequenceMatcher(None, code, obfuscated).ratio()
            
            return {
                'obfuscated': obfuscated,
                'changes': changes,
                'similarity_score': round(1 - similarity, 2),  # Lower = more different
                'mapping': self.mapping
            }
            
        except SyntaxError as e:
            return {
                'error': f'Syntax error in Python code: {str(e)}',
                'obfuscated': code,
                'changes': [],
                'similarity_score': 1.0
            }
    
    def _obfuscate_java(self, code):
        """Obfuscate Java code"""
        changes = []
        obfuscated = code
        
        # Simple regex-based obfuscation for Java
        # Find variable declarations
        var_pattern = r'\b(int|String|double|float|boolean|long)\s+(\w+)\s*='
        matches = re.finditer(var_pattern, code)
        
        self.mapping = {}
        for match in matches:
            var_type = match.group(1)
            var_name = match.group(2)
            
            if var_name not in ['main', 'args', 'System', 'String']:
                new_name = self._generate_var_name()
                self.mapping[var_name] = new_name
                changes.append(f"Renamed '{var_name}' → '{new_name}'")
        
        # Apply replacements
        for old, new in sorted(self.mapping.items(), key=lambda x: -len(x[0])):
            obfuscated = re.sub(r'\b' + re.escape(old) + r'\b', new, obfuscated)
        
        # Add comments
        if 'class' in obfuscated:
            obfuscated = obfuscated.replace('class', '// Auto-generated\nclass', 1)
            changes.append("Added generation comment")
        
        similarity = SequenceMatcher(None, code, obfuscated).ratio()
        
        return {
            'obfuscated': obfuscated,
            'changes': changes,
            'similarity_score': round(1 - similarity, 2),
            'mapping': self.mapping
        }
    
    def _extract_variables(self, tree):
        """Extract variable names from AST"""
        variables = set()
        
        for node in ast.walk(tree):
            if isinstance(node, ast.Name):
                variables.add(node.id)
            elif isinstance(node, ast.arg):
                variables.add(node.arg)
        
        # Filter out built-ins and common names
        builtins = {'print', 'len', 'range', 'int', 'str', 'list', 'dict', 'True', 'False', 'None'}
        return variables - builtins
    
    def _generate_var_name(self):
        """Generate obfuscated variable name"""
        self.var_counter += 1
        prefixes = ['var', 'temp', 'data', 'value', 'result', 'input', 'output']
        return f"{random.choice(prefixes)}{self.var_counter}"
    
    def _generate_func_name(self):
        """Generate obfuscated function name"""
        self.func_counter += 1
        return f"func{self.func_counter}"
