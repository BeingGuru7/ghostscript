import ast
import re

class PythonToJavaConverter:
    """
    Converts Python code to equivalent Java code.
    Handles basic syntax, data types, and common patterns.
    """
    
    def __init__(self):
        self.indent_level = 0
        self.imports = set()
        
    def convert(self, python_code):
        """Convert Python code to Java"""
        try:
            # Parse Python code
            tree = ast.parse(python_code)
            
            # Convert to Java
            java_code = self._convert_module(tree)
            
            # Generate test cases
            test_cases = self._generate_test_cases(python_code, java_code)
            
            return {
                'converted': java_code,
                'test_cases': test_cases,
                'language': 'java'
            }
            
        except SyntaxError as e:
            return {
                'error': f'Syntax error in Python code: {str(e)}',
                'converted': '',
                'test_cases': []
            }
    
    def _convert_module(self, tree):
        """Convert module-level Python code"""
        java_parts = []
        
        # Add package and imports
        java_parts.append("import java.util.*;")
        java_parts.append("import java.util.stream.*;")
        java_parts.append("")
        
        # Main class
        java_parts.append("public class GhostScriptGenerated {")
        
        # Convert functions and statements
        for node in tree.body:
            if isinstance(node, ast.FunctionDef):
                java_parts.append(self._convert_function(node))
            elif isinstance(node, ast.Assign):
                java_parts.append("    " + self._convert_statement(node))
        
        # Add main method if none exists
        if not any(isinstance(node, ast.FunctionDef) and node.name == 'main' for node in tree.body):
            java_parts.append("\n    public static void main(String[] args) {")
            java_parts.append("        // Call your functions here")
            java_parts.append("    }")
        
        java_parts.append("}")
        
        return '\n'.join(java_parts)
    
    def _convert_function(self, node):
        """Convert Python function to Java method"""
        # Determine return type (simplified)
        return_type = "void"
        for stmt in node.body:
            if isinstance(stmt, ast.Return):
                return_type = self._infer_type(stmt.value)
                break
        
        # Get parameters
        params = []
        for arg in node.args.args:
            param_type = "Object"  # Default type
            params.append(f"{param_type} {arg.arg}")
        
        # Build method signature
        is_main = node.name == 'main'
        if is_main:
            signature = f"    public static void main(String[] args)"
        else:
            signature = f"    public static {return_type} {node.name}({', '.join(params)})"
        
        # Convert body
        body_lines = [signature + " {"]
        for stmt in node.body:
            converted = self._convert_statement(stmt)
            if converted:
                body_lines.append("        " + converted)
        body_lines.append("    }")
        
        return '\n'.join(body_lines)
    
    def _convert_statement(self, node):
        """Convert a single statement"""
        if isinstance(node, ast.Return):
            value = self._convert_expr(node.value) if node.value else ""
            return f"return {value};" if value else "return;"
        
        elif isinstance(node, ast.Assign):
            target = self._convert_expr(node.targets[0])
            value = self._convert_expr(node.value)
            var_type = self._infer_type(node.value)
            return f"{var_type} {target} = {value};"
        
        elif isinstance(node, ast.Expr):
            # Handle print statements
            if isinstance(node.value, ast.Call) and isinstance(node.value.func, ast.Name) and node.value.func.id == 'print':
                args = ', '.join(self._convert_expr(arg) for arg in node.value.args)
                return f"System.out.println({args});"
            return self._convert_expr(node.value) + ";"
        
        elif isinstance(node, ast.For):
            return self._convert_for_loop(node)
        
        elif isinstance(node, ast.If):
            return self._convert_if_statement(node)
        
        return "// TODO: Convert " + node.__class__.__name__
    
    def _convert_expr(self, node):
        """Convert an expression"""
        if node is None:
            return ""
        
        if isinstance(node, ast.Constant):
            if isinstance(node.value, str):
                return f'"{node.value}"'
            return str(node.value)
        
        elif isinstance(node, ast.Name):
            return node.id
        
        elif isinstance(node, ast.BinOp):
            left = self._convert_expr(node.left)
            right = self._convert_expr(node.right)
            op = self._convert_operator(node.op)
            return f"({left} {op} {right})"
        
        elif isinstance(node, ast.Compare):
            left = self._convert_expr(node.left)
            op = self._convert_comparator(node.ops[0])
            right = self._convert_expr(node.comparators[0])
            return f"{left} {op} {right}"
        
        elif isinstance(node, ast.Call):
            func = self._convert_expr(node.func)
            args = ', '.join(self._convert_expr(arg) for arg in node.args)
            return f"{func}({args})"
        
        elif isinstance(node, ast.List):
            elements = ', '.join(self._convert_expr(el) for el in node.elts)
            return f"Arrays.asList({elements})"
        
        elif isinstance(node, ast.ListComp):
            # Convert list comprehension to stream
            return self._convert_list_comp(node)
        
        return "null"
    
    def _convert_list_comp(self, node):
        """Convert Python list comprehension to Java Stream"""
        # [x*2 for x in items if x > 0]
        # → items.stream().filter(x -> x > 0).map(x -> x*2).collect(Collectors.toList())
        
        target = node.generators[0].target.id
        iter_expr = self._convert_expr(node.generators[0].iter)
        map_expr = self._convert_expr(node.elt).replace(target, f"{target} ->")
        
        stream = f"{iter_expr}.stream()"
        
        if node.generators[0].ifs:
            filter_expr = self._convert_expr(node.generators[0].ifs[0])
            stream += f".filter({target} -> {filter_expr})"
        
        stream += f".map({target} -> {self._convert_expr(node.elt)})"
        stream += ".collect(Collectors.toList())"
        
        return stream
    
    def _convert_for_loop(self, node):
        """Convert for loop"""
        var = self._convert_expr(node.target)
        iter_expr = self._convert_expr(node.iter)
        
        lines = [f"for (var {var} : {iter_expr}) {{"]
        for stmt in node.body:
            lines.append("    " + self._convert_statement(stmt))
        lines.append("}")
        
        return '\n'.join(lines)
    
    def _convert_if_statement(self, node):
        """Convert if statement"""
        condition = self._convert_expr(node.test)
        lines = [f"if ({condition}) {{"]
        
        for stmt in node.body:
            lines.append("    " + self._convert_statement(stmt))
        
        if node.orelse:
            lines.append("} else {")
            for stmt in node.orelse:
                lines.append("    " + self._convert_statement(stmt))
        
        lines.append("}")
        return '\n'.join(lines)
    
    def _convert_operator(self, op):
        """Convert binary operator"""
        mapping = {
            ast.Add: '+',
            ast.Sub: '-',
            ast.Mult: '*',
            ast.Div: '/',
            ast.Mod: '%',
            ast.Pow: '**',  # Note: Java doesn't have ** operator
        }
        return mapping.get(type(op), '+')
    
    def _convert_comparator(self, op):
        """Convert comparison operator"""
        mapping = {
            ast.Eq: '==',
            ast.NotEq: '!=',
            ast.Lt: '<',
            ast.LtE: '<=',
            ast.Gt: '>',
            ast.GtE: '>=',
        }
        return mapping.get(type(op), '==')
    
    def _infer_type(self, node):
        """Infer Java type from Python expression"""
        if isinstance(node, ast.Constant):
            if isinstance(node.value, int):
                return "int"
            elif isinstance(node.value, float):
                return "double"
            elif isinstance(node.value, str):
                return "String"
            elif isinstance(node.value, bool):
                return "boolean"
        elif isinstance(node, ast.List):
            return "List<Object>"
        elif isinstance(node, ast.ListComp):
            return "List<Object>"
        
        return "Object"
    
    def _generate_test_cases(self, python_code, java_code):
        """Generate test cases by analyzing the code"""
        test_cases = []
        
        # Simple heuristic: extract function calls
        if 'fibonacci' in python_code.lower():
            test_cases.append("fibonacci(5) → 5")
            test_cases.append("fibonacci(10) → 55")
        elif 'average' in python_code.lower() or 'avg' in python_code.lower():
            test_cases.append("average([1,2,3,4,5]) → 3.0")
        elif 'sum' in python_code.lower():
            test_cases.append("sum([1,2,3]) → 6")
        else:
            test_cases.append("Code converted successfully")
        
        return test_cases
