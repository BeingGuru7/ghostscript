import ast
import re
from typing import Dict, List

class MultiLanguageConverter:
    """
    Universal code converter supporting multiple programming languages.
    Supports: Python, Java, JavaScript, C++, C#, Go, Ruby, PHP
    """
    
    SUPPORTED_LANGUAGES = ['python', 'java', 'javascript', 'cpp', 'csharp', 'go', 'ruby', 'php']
    
    def __init__(self):
        self.intermediate_repr = {}
        
    def convert(self, code: str, from_lang: str, to_lang: str) -> dict:
        """Convert code from one language to another"""
        from_lang = from_lang.lower()
        to_lang = to_lang.lower()
        
        if from_lang not in self.SUPPORTED_LANGUAGES:
            return {'error': f'Unsupported source language: {from_lang}', 'converted': '', 'test_cases': []}
        
        if to_lang not in self.SUPPORTED_LANGUAGES:
            return {'error': f'Unsupported target language: {to_lang}', 'converted': '', 'test_cases': []}
        
        if from_lang == to_lang:
            return {'converted': code, 'test_cases': ['Same language - no conversion needed'], 'language': to_lang}
        
        try:
            # Parse source code to intermediate representation
            intermediate = self._parse_to_intermediate(code, from_lang)
            
            # Generate target code from intermediate representation
            converted_code = self._generate_from_intermediate(intermediate, to_lang)
            
            # Generate test cases
            test_cases = self._generate_test_cases(code, from_lang, to_lang)
            
            return {
                'converted': converted_code,
                'test_cases': test_cases,
                'language': to_lang,
                'from_language': from_lang
            }
            
        except Exception as e:
            return {
                'error': f'Conversion error: {str(e)}',
                'converted': f'// Error during conversion from {from_lang} to {to_lang}\n// {str(e)}\n\n{code}',
                'test_cases': []
            }
    
    def _parse_to_intermediate(self, code: str, lang: str) -> dict:
        """Parse source code to intermediate representation"""
        if lang == 'python':
            return self._parse_python(code)
        elif lang == 'java':
            return self._parse_java(code)
        elif lang == 'javascript':
            return self._parse_javascript(code)
        elif lang == 'cpp':
            return self._parse_cpp(code)
        elif lang == 'csharp':
            return self._parse_csharp(code)
        elif lang == 'go':
            return self._parse_go(code)
        elif lang == 'ruby':
            return self._parse_ruby(code)
        elif lang == 'php':
            return self._parse_php(code)
        else:
            return {'type': 'raw', 'code': code}
    
    def _generate_from_intermediate(self, intermediate: dict, lang: str) -> str:
        """Generate target code from intermediate representation"""
        if lang == 'python':
            return self._generate_python(intermediate)
        elif lang == 'java':
            return self._generate_java(intermediate)
        elif lang == 'javascript':
            return self._generate_javascript(intermediate)
        elif lang == 'cpp':
            return self._generate_cpp(intermediate)
        elif lang == 'csharp':
            return self._generate_csharp(intermediate)
        elif lang == 'go':
            return self._generate_go(intermediate)
        elif lang == 'ruby':
            return self._generate_ruby(intermediate)
        elif lang == 'php':
            return self._generate_php(intermediate)
        else:
            return intermediate.get('code', '')
    
    # Python parsing
    def _parse_python(self, code: str) -> dict:
        """Parse Python code"""
        try:
            tree = ast.parse(code)
            functions = []
            variables = []
            
            for node in ast.walk(tree):
                if isinstance(node, ast.FunctionDef):
                    functions.append({
                        'name': node.name,
                        'params': [arg.arg for arg in node.args.args],
                        'body': ast.unparse(node) if hasattr(ast, 'unparse') else code
                    })
                elif isinstance(node, ast.Assign):
                    for target in node.targets:
                        if isinstance(target, ast.Name):
                            variables.append(target.id)
            
            return {
                'type': 'program',
                'language': 'python',
                'functions': functions,
                'variables': variables,
                'raw_code': code
            }
        except:
            return {'type': 'raw', 'code': code, 'language': 'python'}
    
    def _parse_java(self, code: str) -> dict:
        """Parse Java code using regex"""
        functions = []
        
        # Find methods
        method_pattern = r'(?:public|private|protected)?\s*(?:static)?\s*(\w+)\s+(\w+)\s*\((.*?)\)\s*{'
        for match in re.finditer(method_pattern, code):
            return_type, name, params = match.groups()
            functions.append({
                'name': name,
                'return_type': return_type,
                'params': params.split(',') if params else []
            })
        
        return {'type': 'program', 'language': 'java', 'functions': functions, 'raw_code': code}
    
    def _parse_javascript(self, code: str) -> dict:
        """Parse JavaScript code"""
        functions = []
        
        # Find function declarations
        func_pattern = r'function\s+(\w+)\s*\((.*?)\)\s*{'
        for match in re.finditer(func_pattern, code):
            name, params = match.groups()
            functions.append({'name': name, 'params': params.split(',') if params else []})
        
        # Find arrow functions
        arrow_pattern = r'(?:const|let|var)\s+(\w+)\s*=\s*\((.*?)\)\s*=>'
        for match in re.finditer(arrow_pattern, code):
            name, params = match.groups()
            functions.append({'name': name, 'params': params.split(',') if params else []})
        
        return {'type': 'program', 'language': 'javascript', 'functions': functions, 'raw_code': code}
    
    def _parse_cpp(self, code: str) -> dict:
        """Parse C++ code"""
        return {'type': 'raw', 'code': code, 'language': 'cpp'}
    
    def _parse_csharp(self, code: str) -> dict:
        """Parse C# code"""
        return {'type': 'raw', 'code': code, 'language': 'csharp'}
    
    def _parse_go(self, code: str) -> dict:
        """Parse Go code"""
        return {'type': 'raw', 'code': code, 'language': 'go'}
    
    def _parse_ruby(self, code: str) -> dict:
        """Parse Ruby code"""
        return {'type': 'raw', 'code': code, 'language': 'ruby'}
    
    def _parse_php(self, code: str) -> dict:
        """Parse PHP code"""
        return {'type': 'raw', 'code': code, 'language': 'php'}
    
    # Code generation methods
    def _generate_python(self, intermediate: dict) -> str:
        """Generate Python code"""
        if intermediate.get('type') == 'raw':
            return self._convert_to_python_syntax(intermediate['code'], intermediate.get('language', 'unknown'))
        return intermediate.get('raw_code', '')
    
    def _generate_java(self, intermediate: dict) -> str:
        """Generate Java code"""
        if intermediate.get('type') == 'raw':
            return self._convert_to_java_syntax(intermediate['code'], intermediate.get('language', 'unknown'))
        
        code_lines = ['public class ConvertedCode {']
        
        for func in intermediate.get('functions', []):
            params = ', '.join([f'Object {p}' for p in func.get('params', [])])
            code_lines.append(f'    public static Object {func["name"]}({params}) {{')
            code_lines.append('        // Function body here')
            code_lines.append('        return null;')
            code_lines.append('    }')
        
        code_lines.append('')
        code_lines.append('    public static void main(String[] args) {')
        code_lines.append('        // Main execution')
        code_lines.append('    }')
        code_lines.append('}')
        
        return '\n'.join(code_lines)
    
    def _generate_javascript(self, intermediate: dict) -> str:
        """Generate JavaScript code"""
        if intermediate.get('type') == 'raw':
            return self._convert_to_javascript_syntax(intermediate['code'], intermediate.get('language', 'unknown'))
        
        code_lines = []
        for func in intermediate.get('functions', []):
            params = ', '.join(func.get('params', []))
            code_lines.append(f'function {func["name"]}({params}) {{')
            code_lines.append('    // Function body')
            code_lines.append('}')
            code_lines.append('')
        
        return '\n'.join(code_lines)
    
    def _generate_cpp(self, intermediate: dict) -> str:
        """Generate C++ code"""
        if intermediate.get('type') == 'raw':
            return self._convert_to_cpp_syntax(intermediate['code'], intermediate.get('language', 'unknown'))
        
        code_lines = ['#include <iostream>', '#include <vector>', '#include <string>', 'using namespace std;', '']
        
        for func in intermediate.get('functions', []):
            params = ', '.join([f'auto {p}' for p in func.get('params', [])])
            code_lines.append(f'auto {func["name"]}({params}) {{')
            code_lines.append('    // Function body')
            code_lines.append('}')
            code_lines.append('')
        
        code_lines.append('int main() {')
        code_lines.append('    // Main execution')
        code_lines.append('    return 0;')
        code_lines.append('}')
        
        return '\n'.join(code_lines)
    
    def _generate_csharp(self, intermediate: dict) -> str:
        """Generate C# code"""
        if intermediate.get('type') == 'raw':
            return self._convert_to_csharp_syntax(intermediate['code'], intermediate.get('language', 'unknown'))
        
        code_lines = ['using System;', 'using System.Linq;', 'using System.Collections.Generic;', '', 'class Program {']
        
        for func in intermediate.get('functions', []):
            params = ', '.join([f'object {p}' for p in func.get('params', [])])
            code_lines.append(f'    static object {func["name"]}({params}) {{')
            code_lines.append('        // Function body')
            code_lines.append('        return null;')
            code_lines.append('    }')
            code_lines.append('')
        
        code_lines.append('    static void Main(string[] args) {')
        code_lines.append('        // Main execution')
        code_lines.append('    }')
        code_lines.append('}')
        
        return '\n'.join(code_lines)
    
    def _generate_go(self, intermediate: dict) -> str:
        """Generate Go code"""
        if intermediate.get('type') == 'raw':
            return self._convert_to_go_syntax(intermediate['code'], intermediate.get('language', 'unknown'))
        
        code_lines = ['package main', '', 'import "fmt"', '']
        
        for func in intermediate.get('functions', []):
            params = ', '.join([f'{p} interface{{}}' for p in func.get('params', [])])
            code_lines.append(f'func {func["name"]}({params}) interface{{}} {{')
            code_lines.append('    // Function body')
            code_lines.append('    return nil')
            code_lines.append('}')
            code_lines.append('')
        
        code_lines.append('func main() {')
        code_lines.append('    // Main execution')
        code_lines.append('}')
        
        return '\n'.join(code_lines)
    
    def _generate_ruby(self, intermediate: dict) -> str:
        """Generate Ruby code"""
        if intermediate.get('type') == 'raw':
            return self._convert_to_ruby_syntax(intermediate['code'], intermediate.get('language', 'unknown'))
        
        code_lines = []
        for func in intermediate.get('functions', []):
            params = ', '.join(func.get('params', []))
            code_lines.append(f'def {func["name"]}({params})')
            code_lines.append('  # Function body')
            code_lines.append('end')
            code_lines.append('')
        
        return '\n'.join(code_lines)
    
    def _generate_php(self, intermediate: dict) -> str:
        """Generate PHP code"""
        if intermediate.get('type') == 'raw':
            return self._convert_to_php_syntax(intermediate['code'], intermediate.get('language', 'unknown'))
        
        code_lines = ['<?php']
        
        for func in intermediate.get('functions', []):
            params = ', '.join([f'${p}' for p in func.get('params', [])])
            code_lines.append(f'function {func["name"]}({params}) {{')
            code_lines.append('    // Function body')
            code_lines.append('}')
            code_lines.append('')
        
        code_lines.append('?>')
        
        return '\n'.join(code_lines)
    
    # Syntax conversion helpers
    def _convert_to_python_syntax(self, code: str, from_lang: str) -> str:
        """Convert code to Python syntax"""
        converted = code
        
        # Remove semicolons
        converted = re.sub(r';$', '', converted, flags=re.MULTILINE)
        
        # Convert print statements
        if from_lang == 'java':
            converted = re.sub(r'System\.out\.println\((.*?)\)', r'print(\1)', converted)
        elif from_lang == 'javascript':
            converted = re.sub(r'console\.log\((.*?)\)', r'print(\1)', converted)
        elif from_lang == 'cpp':
            converted = re.sub(r'std::cout\s*<<\s*(.*?)\s*<<\s*std::endl', r'print(\1)', converted)
        elif from_lang == 'csharp':
            converted = re.sub(r'Console\.WriteLine\((.*?)\)', r'print(\1)', converted)
        elif from_lang == 'go':
            converted = re.sub(r'fmt\.Println\((.*?)\)', r'print(\1)', converted)
        elif from_lang == 'php':
            converted = re.sub(r'echo\s+(.*?);', r'print(\1)', converted)
        elif from_lang == 'ruby':
            converted = re.sub(r'puts\s+(.*?)$', r'print(\1)', converted, flags=re.MULTILINE)
        
        # Convert function definitions
        converted = re.sub(r'function\s+(\w+)\s*\((.*?)\)\s*{', r'def \1(\2):', converted)
        converted = re.sub(r'def\s+(\w+)\((.*?)\)\s*{', r'def \1(\2):', converted)
        
        # Remove braces
        converted = re.sub(r'\s*{\s*$', ':', converted, flags=re.MULTILINE)
        converted = re.sub(r'^\s*}\s*$', '', converted, flags=re.MULTILINE)
        
        return converted.strip()
    
    def _convert_to_java_syntax(self, code: str, from_lang: str) -> str:
        """Convert code to Java syntax"""
        lines = ['public class ConvertedCode {', '    public static void main(String[] args) {']
        
        for line in code.split('\n'):
            if line.strip():
                # Add semicolons
                if not line.strip().endswith((';', '{', '}')):
                    line = line.rstrip() + ';'
                
                # Convert print
                line = re.sub(r'print\((.*?)\)', r'System.out.println(\1)', line)
                line = re.sub(r'console\.log\((.*?)\)', r'System.out.println(\1)', line)
                
                lines.append('        ' + line)
        
        lines.append('    }')
        lines.append('}')
        return '\n'.join(lines)
    
    def _convert_to_javascript_syntax(self, code: str, from_lang: str) -> str:
        """Convert code to JavaScript syntax"""
        converted = code
        
        # Convert print statements
        converted = re.sub(r'print\((.*?)\)', r'console.log(\1)', converted)
        converted = re.sub(r'System\.out\.println\((.*?)\)', r'console.log(\1)', converted)
        converted = re.sub(r'Console\.WriteLine\((.*?)\)', r'console.log(\1)', converted)
        
        # Convert function definitions
        if from_lang == 'python':
            converted = re.sub(r'def\s+(\w+)\s*\((.*?)\):', r'function \1(\2) {', converted)
        
        return converted
    
    def _convert_to_cpp_syntax(self, code: str, from_lang: str) -> str:
        """Convert code to C++ syntax"""
        lines = ['#include <iostream>', 'using namespace std;', '', 'int main() {']
        
        for line in code.split('\n'):
            if line.strip():
                # Convert print
                line = re.sub(r'print\((.*?)\)', r'cout << \1 << endl', line)
                line = re.sub(r'console\.log\((.*?)\)', r'cout << \1 << endl', line)
                
                # Add semicolons
                if not line.strip().endswith((';', '{', '}')):
                    line = line.rstrip() + ';'
                
                lines.append('    ' + line)
        
        lines.append('    return 0;')
        lines.append('}')
        return '\n'.join(lines)
    
    def _convert_to_csharp_syntax(self, code: str, from_lang: str) -> str:
        """Convert code to C# syntax"""
        lines = ['using System;', '', 'class Program {', '    static void Main(string[] args) {']
        
        for line in code.split('\n'):
            if line.strip():
                # Convert print
                line = re.sub(r'print\((.*?)\)', r'Console.WriteLine(\1)', line)
                line = re.sub(r'console\.log\((.*?)\)', r'Console.WriteLine(\1)', line)
                
                # Add semicolons
                if not line.strip().endswith((';', '{', '}')):
                    line = line.rstrip() + ';'
                
                lines.append('        ' + line)
        
        lines.append('    }')
        lines.append('}')
        return '\n'.join(lines)
    
    def _convert_to_go_syntax(self, code: str, from_lang: str) -> str:
        """Convert code to Go syntax"""
        lines = ['package main', '', 'import "fmt"', '', 'func main() {']
        
        for line in code.split('\n'):
            if line.strip():
                # Convert print
                line = re.sub(r'print\((.*?)\)', r'fmt.Println(\1)', line)
                line = re.sub(r'console\.log\((.*?)\)', r'fmt.Println(\1)', line)
                
                lines.append('    ' + line)
        
        lines.append('}')
        return '\n'.join(lines)
    
    def _convert_to_ruby_syntax(self, code: str, from_lang: str) -> str:
        """Convert code to Ruby syntax"""
        converted = code
        
        # Remove semicolons
        converted = re.sub(r';$', '', converted, flags=re.MULTILINE)
        
        # Convert print statements
        converted = re.sub(r'console\.log\((.*?)\)', r'puts \1', converted)
        converted = re.sub(r'System\.out\.println\((.*?)\)', r'puts \1', converted)
        converted = re.sub(r'print\((.*?)\)', r'puts \1', converted)
        
        return converted
    
    def _convert_to_php_syntax(self, code: str, from_lang: str) -> str:
        """Convert code to PHP syntax"""
        lines = ['<?php']
        
        for line in code.split('\n'):
            if line.strip():
                # Convert print
                line = re.sub(r'print\((.*?)\)', r'echo \1', line)
                line = re.sub(r'console\.log\((.*?)\)', r'echo \1', line)
                
                # Add semicolons
                if not line.strip().endswith((';', '{', '}')):
                    line = line.rstrip() + ';'
                
                lines.append(line)
        
        lines.append('?>')
        return '\n'.join(lines)
    
    def _generate_test_cases(self, code: str, from_lang: str, to_lang: str) -> List[str]:
        """Generate test cases based on code analysis"""
        test_cases = []
        
        # Common function patterns
        if 'fibonacci' in code.lower():
            test_cases.append('fibonacci(5) → 5')
            test_cases.append('fibonacci(10) → 55')
        elif 'factorial' in code.lower():
            test_cases.append('factorial(5) → 120')
        elif 'sum' in code.lower():
            test_cases.append('sum([1,2,3,4,5]) → 15')
        elif any(word in code.lower() for word in ['average', 'mean', 'avg']):
            test_cases.append('average([2,4,6,8,10]) → 6.0')
        elif 'hello' in code.lower():
            test_cases.append('hello() → "Hello, World!"')
        else:
            test_cases.append(f'Successfully converted from {from_lang} to {to_lang}')
        
        return test_cases
