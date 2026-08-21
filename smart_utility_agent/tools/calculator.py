# only these operators are allowed inside the calculator - this keeps it SAFE
# (we never use python's built-in eval() because that could run any code at all)
import ast
import operator

from langchain_core.tools import tool

_allowed_operators = {
    ast.Add: operator.add,       # +
    ast.Sub: operator.sub,       # -
    ast.Mult: operator.mul,      # *
    ast.Div: operator.truediv,   # /
    ast.Pow: operator.pow,       # **
    ast.USub: operator.neg,      # unary minus, e.g. -5
}


def _safe_eval(node):
    """walks the parsed expression piece by piece and only allows
    plain numbers and the operators listed above."""
    if isinstance(node, ast.Constant):        # a plain number like 5 or 3.14
        return node.value
    if isinstance(node, ast.BinOp):           # something like a + b
        left = _safe_eval(node.left)
        right = _safe_eval(node.right)
        op_func = _allowed_operators[type(node.op)]
        return op_func(left, right)
    if isinstance(node, ast.UnaryOp):         # something like -5
        operand = _safe_eval(node.operand)
        op_func = _allowed_operators[type(node.op)]
        return op_func(operand)
    raise ValueError("Only numbers and + - * / ** are allowed here")


@tool
def calculator(expression: str) -> str:
    """Use this tool whenever the user asks for ANY kind of math -
    addition, subtraction, multiplication, division, percentages, GST,
    discounts, powers, etc. Always use this tool instead of doing the
    maths in your head, even if the calculation looks simple.

    Pass a plain arithmetic expression as a string, for example:
    "74500 * 0.18"          -> to find 18% of 74500
    "50000 + (50000 * 0.12)" -> to add 12% on top of 50000
    "(120 + 80) / 4"

    You can write "18%" directly too - it will be converted to 0.18
    automatically. Don't include currency symbols like Rs or INR.
    """
    # clean up the expression a little bit before parsing it
    cleaned = expression.replace("₹", "").replace(",", "").replace("%", "/100")

    try:
        parsed = ast.parse(cleaned, mode="eval")
        result = _safe_eval(parsed.body)
    except Exception as e:
        return f"Sorry, I could not calculate '{expression}'. Error: {e}"

    return f"{cleaned} = {result}"
