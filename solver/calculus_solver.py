from sympy import symbols, sympify, diff, integrate, latex
import re

# def solve_calculus(expr):
#     x = symbols("x")
#     expr = expr.strip()
#     expr = expr.replace("^", "**")
#     steps = [{
#         "explanation": "Given function",
#         "latex": latex(expr)
#     }]
#     if expr.startswith("d/dx") :
#         inner = expr.replace("d/dx", "").strip()
#
#         sym_expr = sympify(inner)
#         result = diff(sym_expr, x)
#
#         steps.append({
#             "explanation":"Take the derivative with respect to x",
#             "latex":latex(result)
#         })
#
#         return "Derivative", steps, latex(result)
#     if expr.startswith("int") or expr.startswith("∫"):
#         inner = re.sub(r'^(integrate|integral|integration|int)\s*', '', expr).strip()
#
#         sym_expr = sympify(inner)
#         steps = [{
#             "explanation":"Given function",
#             "latex":latex(sym_expr)
#         }]
#         result = integrate(sym_expr, x)
#         steps.append({
#             "explanation":"Integrate with respect to x",
#             "latex":latex(result) + " + C"
#         })
#
#         return steps, latex(result) + " + C"
#
#     return None, None, None
from sympy import symbols, sympify, diff, integrate, latex
import re

x = symbols("x")


def solve_derivative(expr):
    expr = expr.replace("^", "**")

    if expr.startswith(("diff", "d/dx")):
        inner = re.sub(r'^(diff|d/dx)\s*', '', expr)
    else:
        inner = expr

    sym_expr = sympify(inner)

    steps = [{
        "explanation": "Given function",
        "latex": latex(sym_expr)
    }]

    result = diff(sym_expr, x)

    steps.append({
        "explanation": "Take the derivative with respect to x",
        "latex": latex(result)
    })

    return steps, latex(result)


def solve_integral(expr):
    """
    Solve integral problems like:
    integral x^3
    int x^2 + 3x
    ∫ x^3
    """

    expr = expr.replace("^", "**")

    inner = re.sub(
        r'^(integrate|integral|integration|int|∫)\s*',
        '',
        expr
    ).strip()

    sym_expr = sympify(inner)

    steps = [{
        "explanation": "Given function",
        "latex": latex(sym_expr)
    }]

    result = integrate(sym_expr, x)

    steps.append({
        "explanation": "Integrate with respect to x",
        "latex": latex(result) + " + C"
    })

    return steps, latex(result) + " + C"


def solve_calculus(expr):
    """
    Main calculus router.
    Detects whether the user wants derivative or integral.
    """

    expr = expr.strip()

    if expr.startswith("d/dx"):
        steps, answer = solve_derivative(expr)
        return "Derivative", steps, answer

    if expr.startswith(("int", "integral", "integration", "integrate", "∫")):
        steps, answer = solve_integral(expr)
        return "Integral", steps, answer

    return None, None, None