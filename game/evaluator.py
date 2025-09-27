import ast
import math

try:
    import numpy as np
except ImportError:
    np = None  # Optional; code still works with plain floats

# Allowed math functions and constants
ALLOWED_FUNCS = {
    "sin": (math.sin, np.sin if np is not None else None),
    "cos": (math.cos, np.cos if np is not None else None),
    "exp": (math.exp, np.exp if np is not None else None),
}
ALLOWED_CONSTS = {"pi": math.pi, "e": math.e}

# Allowed AST nodes and operators
ALLOWED_BINOPS = (ast.Add, ast.Sub, ast.Mult, ast.Div, ast.Pow)
ALLOWED_UNARYOPS = (ast.UAdd, ast.USub)


class SafeEvaluator(ast.NodeVisitor):
    def __init__(self, var_names=("x",)):
        self.var_names = set(var_names)

    def generic_visit(self, node):
        raise ValueError(f"Disallowed syntax: {type(node).__name__}")

    def visit_Expression(self, node):
        return self.visit(node.body)

    def visit_Name(self, node):
        if node.id in self.var_names:
            return ("var", node.id)
        if node.id in ALLOWED_CONSTS:
            return ("const", ALLOWED_CONSTS[node.id])
        raise ValueError(f"Unknown name: {node.id}")

    def visit_Call(self, node):
        if not isinstance(node.func, ast.Name):
            raise ValueError("Only simple function calls are allowed")
        fname = node.func.id
        if fname not in ALLOWED_FUNCS:
            raise ValueError(f"Function '{fname}' is not allowed")
        if len(node.args) != 1 or node.keywords:
            raise ValueError(f"Function '{fname}' takes exactly one argument")
        arg = self.visit(node.args[0])
        return ("call", fname, arg)

    def visit_BinOp(self, node):
        if not isinstance(node.op, ALLOWED_BINOPS):
            raise ValueError(f"Operator {type(node.op).__name__} is not allowed")
        left = self.visit(node.left)
        right = self.visit(node.right)
        op = node.op
        return ("binop", op, left, right)

    def visit_UnaryOp(self, node):
        if not isinstance(node.op, ALLOWED_UNARYOPS):
            raise ValueError(f"Unary operator {type(node.op).__name__} is not allowed")
        operand = self.visit(node.operand)
        op = node.op
        return ("unary", op, operand)

    def visit_Num(self, node):  # Py<3.8
        return ("const", node.n)

    def visit_Constant(self, node):  # Py>=3.8
        if isinstance(node.value, (int, float)):
            return ("const", float(node.value))
        raise ValueError("Only numeric constants are allowed")


def _is_array_like(x):
    return np is not None and isinstance(x, np.ndarray)


def _apply_func(fname, val):
    f_math, f_np = ALLOWED_FUNCS[fname]
    if _is_array_like(val):
        if f_np is None:
            raise ValueError("NumPy not available for array evaluation")
        return f_np(val)
    return f_math(val)


def _eval_ast(ast_tuple, env):
    kind = ast_tuple[0]

    if kind == "const":
        return ast_tuple[1]

    if kind == "var":
        name = ast_tuple[1]
        if name not in env:
            raise ValueError(f"Variable '{name}' not provided")
        return env[name]

    if kind == "call":
        _, fname, arg = ast_tuple
        arg_val = _eval_ast(arg, env)
        return _apply_func(fname, arg_val)

    if kind == "unary":
        _, op, operand = ast_tuple
        val = _eval_ast(operand, env)
        if isinstance(op, ast.UAdd):
            return +val
        if isinstance(op, ast.USub):
            return -val

    if kind == "binop":
        _, op, left, right = ast_tuple
        a = _eval_ast(left, env)
        b = _eval_ast(right, env)
        if isinstance(op, ast.Add):
            return a + b
        if isinstance(op, ast.Sub):
            return a - b
        if isinstance(op, ast.Mult):
            return a * b
        if isinstance(op, ast.Div):
            return a / b
        if isinstance(op, ast.Pow):
            return a**b

    # print("+++++++++", op)
    # print("---------", isinstance(op, ast.Add))
    # print("/////////", type(ast.Add))

    raise ValueError("Internal evaluation error")


def compile_safe_function(expr: str, var_name: str = "x"):
    """
    Returns a callable f(x) that safely evaluates `expr` with x as the variable.
    Allowed: numbers, x, pi, e, + - * / **, parentheses, sin(), cos(), exp().
    """
    try:
        tree = ast.parse(expr, mode="eval")
    except SyntaxError as e:
        raise ValueError(f"Syntax error: {e.msg}") from None

    evaluator = SafeEvaluator(var_names=(var_name,))
    ir = evaluator.visit(tree)

    def f(x):
        return _eval_ast(ir, {var_name: x})

    return f
