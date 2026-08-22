import ast
from typing import Dict, List, Any

class CodeParser:
    """Parses source code files using Python's AST to extract structure."""
    
    @staticmethod
    def parse_file(file_path: str) -> Dict[str, Any]:
        with open(file_path, "r", encoding="utf-8") as f:
            source_code = f.read()
            
        tree = ast.parse(source_code)
        
        functions: List[Dict[str, Any]] = []
        classes: List[Dict[str, Any]] = []
        
        for node in ast.walk(tree):
            if isinstance(node, ast.FunctionDef) and not node.name.startswith('_'):
                functions.append({
                    "name": node.name,
                    "args": [arg.arg for arg in node.args.args],
                    "docstring": ast.get_docstring(node) or "No docstring provided."
                })
            elif isinstance(node, ast.ClassDef):
                methods = [
                    n.name for n in node.body 
                    if isinstance(n, ast.FunctionDef)
                ]
                classes.append({
                    "name": node.name,
                    "methods": methods,
                    "docstring": ast.get_docstring(node) or "No docstring provided."
                })
                
        return {
            "file": file_path,
            "functions": functions,
            "classes": classes,
            "raw_code": source_code
        }
