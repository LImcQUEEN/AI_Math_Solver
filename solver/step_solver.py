from sympy import sympify, symbols, Eq, solve, factor, simplify, latex


x = symbols('x')

def solve_quadratic_steps(expr):
    expr = expr.replace("^", "**")

    if "=" not in expr:
        raise ValueError("Not an equation")

    left, right = expr.split("=")

    left_expr = sympify(left)
    right_expr = sympify(right)

    equation = Eq(left_expr, right_expr)

    steps = [{
        "explanation": "Given equation",
        "latex": latex(equation)
    }]

    # Move all terms to one side
    standard = simplify(left_expr - right_expr)

    steps.append({
        "explanation": "Move all terms to one side",
        "latex": latex(standard) + " = 0"
    })

    # Factor
    factored = factor(standard)

    if factored != standard:# Check whether factoring took place or not
        steps.append({
            "explanation": "Factor the equation",
            "latex": latex(factored) + " = 0"
        })

    # Solve
    roots = solve(standard, x)

    final_answer = ", ".join([latex(Eq(x, sol)) for sol in roots])

    steps.append({
        "explanation": "Solve for x",
        "latex": final_answer
    })

    return steps, final_answer
def solve_expression_steps(expr):

    expr = expr.replace("^", "**")

    sym_expr = sympify(expr)

    steps = [{
        "explanation": "Given expression",
        "latex": latex(sym_expr)
    }]

    simplified = simplify(sym_expr)

    if simplified != sym_expr:
        steps.append({
            "explanation": "Simplify expression",
            "latex": latex(simplified)
        })

    factored = factor(simplified)

    if factored != simplified:
        steps.append({
            "explanation": "Factor expression",
            "latex": latex(factored)
        })

    return steps, latex(factored)