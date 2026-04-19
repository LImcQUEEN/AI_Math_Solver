import re

def clean_expression(text: str) -> str:
    text = text.strip().lower()

    # Normalize symbols

    replacements = {
        "−": "-",
        "—": "-",
        "×": "*",
        "÷": "/",
        "solve":"solve",
        "integrate":"integrate",
        "differentiate":"diff",
        "derive" : "diff",
        "simplify": "simplify",
        "factor": "factor",
        "expand": "expand"
    }

    for k, v in replacements.items():
        text = text.replace(k, v)

    # ---- SAFE POWER FIX ----
    # Fix x42, x2, x² → x**2
    # (only when NOT already x**2)
    text = re.sub(
        r"x(?!\*\*)(?:42|2|²)",
        "x**2",
        text
    )

    # numberx → number*x
    text = re.sub(r"(\d)(x)", r"\1*x", text)
    text = text.replace("∫ ", "∫")
    text = text.replace(" d x", "dx")
    text = text.replace(" dx", "dx")
    text = re.sub(r"^(differentiate|derivative|differentiaite|derivate)\s+(.+)", r"d/dx \2", text)#ya toh differentiate likha ho ya derivative ya derivate
    # aur \s this means space bhi ho between this and the equation toh usko find kero aur convert kero
    # text = re.sub(r"^(integrate|integral|integration)\s+(.+)", r"int \2", text)
    text = text.replace("∫", "int ")
    text = re.sub(r"\b(integration|integral|integrate)\b\s+(.+)", r"integrate \2", text)
    text = re.sub(r"\s+", " ", text)
    return text
