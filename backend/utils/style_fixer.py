import ast
import re
import autopep8
from io import StringIO
import sys

class StyleFixer:
    """
    Fixes code style issues for Python and Java.
    Python: PEP8 compliance
    Java: Standard formatting with braces, semicolons, etc.
    """
    
    def fix(self, code, language='python'):
        """Main style fixing entry point"""
        if language.lower() == 'python':
            return self._fix_python_style(code)
        elif language.lower() == 'java':
            return self._fix_java_style(code)
        else:
            return {
                'fixed': code,
                'issues': ['Unsupported language'],
                'changes_count': 0
            }
    
    def _fix_python_style(self, code):
        """Fix Python code style using PEP8"""
        issues = []
        original_code = code
        
        try:
            # Check for syntax errors first
            try:
                ast.parse(code)
            except SyntaxError as e:
                issues.append(f"Syntax error at line {e.lineno}: {e.msg}")
                return {
                    'fixed': code,
                    'issues': issues,
                    'changes_count': 0
                }
            
            # Apply autopep8 formatting
            fixed_code = autopep8.fix_code(code, options={
                'aggressive': 2,
                'max_line_length': 79,
                'experimental': True
            })
            
            # Detect specific issues
            if code != fixed_code:
                # Check indentation
                if any('\t' in line for line in code.split('\n')):
                    issues.append("Fixed tab indentation (replaced with spaces)")
                
                # Check line length
                long_lines = [i+1 for i, line in enumerate(code.split('\n')) if len(line) > 79]
                if long_lines:
                    issues.append(f"Fixed {len(long_lines)} lines exceeding 79 characters")
                
                # Check spacing
                if '  ' in code or code != code.replace('(  ', '(').replace('  )', ')'):
                    issues.append("Fixed spacing around operators and parentheses")
                
                # Check for missing blank lines
                if '\n\ndef' in code and '\n\n\ndef' not in code:
                    issues.append("Added blank lines around function definitions")
                
                # Check trailing whitespace
                if any(line.rstrip() != line for line in code.split('\n')):
                    issues.append("Removed trailing whitespace")
            
            # Additional checks
            lines = fixed_code.split('\n')
            
            # Check for main guard
            if 'def ' in fixed_code and '__main__' not in fixed_code:
                issues.append("Consider adding 'if __name__ == \"__main__\":' guard")
            
            # Check for docstrings
            tree = ast.parse(fixed_code)
            for node in ast.walk(tree):
                if isinstance(node, ast.FunctionDef):
                    if not ast.get_docstring(node):
                        issues.append(f"Function '{node.name}' missing docstring")
            
            if not issues:
                issues.append("Code follows PEP8 style guidelines")
            
            changes_count = sum(1 for a, b in zip(original_code.split('\n'), fixed_code.split('\n')) if a != b)
            
            return {
                'fixed': fixed_code,
                'issues': issues,
                'changes_count': changes_count
            }
            
        except Exception as e:
            return {
                'error': str(e),
                'fixed': code,
                'issues': [f"Error during style fixing: {str(e)}"],
                'changes_count': 0
            }
    
    def _fix_java_style(self, code):
        """Fix Java code style"""
        issues = []
        fixed_code = code
        original_code = code
        
        # Check for missing semicolons
        missing_semicolons = []
        lines = code.split('\n')
        for i, line in enumerate(lines):
            stripped = line.strip()
            # Check if line should end with semicolon
            if stripped and not any(stripped.endswith(char) for char in [';', '{', '}', '//']):
                if any(keyword in stripped for keyword in ['int ', 'String ', 'return ', 'double ', 'float ']):
                    if not stripped.endswith(';'):
                        lines[i] = line + ';'
                        missing_semicolons.append(i+1)
        
        if missing_semicolons:
            fixed_code = '\n'.join(lines)
            issues.append(f"Added missing semicolons on lines: {', '.join(map(str, missing_semicolons[:5]))}")
        
        # Fix indentation
        fixed_code = self._fix_java_indentation(fixed_code)
        if fixed_code != original_code:
            issues.append("Fixed indentation")
        
        # Check for braces
        if '{' in fixed_code and '}' in fixed_code:
            open_braces = fixed_code.count('{')
            close_braces = fixed_code.count('}')
            if open_braces != close_braces:
                issues.append(f"Warning: Mismatched braces ({open_braces} open, {close_braces} close)")
        
        # Check for main method
        if 'public static void main' not in fixed_code and 'class ' in fixed_code:
            issues.append("Consider adding a main() method for execution")
        
        # Fix spacing around operators
        fixed_code = re.sub(r'(\w)=(\w)', r'\1 = \2', fixed_code)
        fixed_code = re.sub(r'(\w)\+(\w)', r'\1 + \2', fixed_code)
        fixed_code = re.sub(r'(\w)-(\w)', r'\1 - \2', fixed_code)
        
        if fixed_code != original_code:
            issues.append("Fixed spacing around operators")
        
        # Check naming conventions
        class_pattern = r'class\s+([a-z]\w*)'
        if re.search(class_pattern, fixed_code):
            issues.append("Class names should start with uppercase (e.g., 'MyClass')")
        
        if not issues:
            issues.append("Code follows Java style conventions")
        
        changes_count = sum(1 for a, b in zip(original_code.split('\n'), fixed_code.split('\n')) if a != b)
        
        return {
            'fixed': fixed_code,
            'issues': issues,
            'changes_count': changes_count
        }
    
    def _fix_java_indentation(self, code):
        """Fix Java code indentation"""
        lines = code.split('\n')
        fixed_lines = []
        indent_level = 0
        
        for line in lines:
            stripped = line.strip()
            
            # Decrease indent for closing braces
            if stripped.startswith('}'):
                indent_level = max(0, indent_level - 1)
            
            # Add indentation
            if stripped:
                fixed_lines.append('    ' * indent_level + stripped)
            else:
                fixed_lines.append('')
            
            # Increase indent for opening braces
            if stripped.endswith('{'):
                indent_level += 1
            
            # Decrease indent after closing brace (if not already done)
            if stripped.endswith('}') and not stripped.startswith('}'):
                indent_level = max(0, indent_level - 1)
        
        return '\n'.join(fixed_lines)
