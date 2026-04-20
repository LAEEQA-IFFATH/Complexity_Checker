import ast

class CodeAnalyzer(ast.NodeVisitor):
    def __init__(self):
        self.loops = 0
        self.nesting = 0
        self.max_nesting = 0
        self.recursion = 0
        self.log_loop = 0
        self.recursive_calls = 0

    def visit_For(self, node):
        self.loops += 1
        self.nesting += 1
        self.max_nesting = max(self.max_nesting, self.nesting)
        self.generic_visit(node)
        self.nesting -= 1

    def visit_While(self, node):
        self.loops += 1
        self.nesting += 1
        self.max_nesting = max(self.max_nesting, self.nesting)

        # 🔍 Detect logarithmic patterns
        for child in ast.walk(node):

            # Case 1: i *= 2 or i //= 2
            if isinstance(child, ast.AugAssign):
                if isinstance(child.op, (ast.Mult, ast.FloorDiv)):
                    self.log_loop = 1

            # Case 2: mid = (left + right) // 2 (binary search style)
            if isinstance(child, ast.Assign):
                if isinstance(child.value, ast.BinOp):
                    if isinstance(child.value.op, ast.FloorDiv):
                        self.log_loop = 1

        self.generic_visit(node)
        self.nesting -= 1

    def visit_FunctionDef(self, node):
        for child in ast.walk(node):
            if isinstance(child, ast.Call):
                if isinstance(child.func, ast.Name) and child.func.id == node.name:
                    self.recursion = 1
                    self.recursive_calls += 1
        self.generic_visit(node)


def extract_features(code):
    tree = ast.parse(code)
    analyzer = CodeAnalyzer()
    analyzer.visit(tree)

    return [
        analyzer.loops,
        analyzer.max_nesting,
        analyzer.recursion,
        analyzer.log_loop,
        analyzer.recursive_calls
    ]