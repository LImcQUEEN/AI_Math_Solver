# import fasttext
# from flask import Flask, request, jsonify
# from flask_cors import CORS
# from solver.calculus_solver import solve_calculus
# from solver.clean_math import clean_expression
# from solver.step_solver import (
#     solve_quadratic_steps,
#     solve_expression_steps
# )
# detector_model = fasttext.load_model("models/detector.bin")
# classifier_model = fasttext.load_model("models/classifier.bin")
# def light_cleaner(text):
#     text = text.lower().strip()
#     text = " ".join(text.split()) #Splits text into individual word than join them back together with single spaces
#     return text
# def analyze_input(text):
#     label, conf = detector_model.predict(text)
#     if conf[0] < 0.85 or label[0] == "__label__notmath":
#         #Fasttext return an array of prediction but the highest and most
#         #Accurate prediction is stored in index zero so if the highest
#         #Prediction is notmath so it is not a math equation
#         return {
#             "is_math": False,
#             "category": None,
#             "confidence": float(conf[0])
#         }
#     category, conf2 = classifier_model.predict(text)
#     return {
#         "is_math": True,
#         "category": category[0].replace("__label__", ""),#Remove label word
#         "confidence": float(conf2[0])
#     }
# app = Flask(__name__)
# CORS(app)
# @app.route("/", methods=["GET"])
# def home():
#     return "Flask API is running"
#
# @app.route("/solve-text", methods=["POST"])
# def solve_text():
#     try:
#         data = request.get_json()#Frontend send JSON
#         print("RAW JSON:", data)
#
#         if not data or "input" not in data:
#             return jsonify({"error": "No input provided"}), 400 #400 error indicates user side error
#
#         raw = data["input"].strip().lower()
#
#         if len(raw) > 300:
#             return jsonify({
#                 "type": "Invalid Input",
#                 "message": "Input too long"
#             })
#         # First check either the user has inputted any data or the data is
#         # Under a desired or fixed limit then send it to Fasttext
#         analysis = analyze_input(raw)
#         print("AI ANALYSIS:", analysis)
#         calculus_keywords = ["derivative", "differentiate", "d/dx", "d/dy", "integral", "integrate", "∫"]
#         if any(keyword in raw.lower() for keyword in calculus_keywords):
#             analysis["category"] = "calculus"
#         if not analysis["is_math"]:# 07/03/2026 Model is weak need to provide it more training data
#             return jsonify({
#                 "type": "Non-Math",
#                 "message": "Input is not a math problem",
#                 "confidence": analysis["confidence"]
#             })
#         ai_input = light_cleaner(raw)
#         cleaned = clean_expression(ai_input)
#         print("CLEANED:", cleaned)
#
#         category = analysis["category"]
#         is_calculus_expr = cleaned.startswith(("d/dx", "d/dy", "int", "∫", "integrate", "diff"))
#         if is_calculus_expr or category in ["calculus", "derivative", "integral"]:
#             try:
#                 if cleaned.startswith(("int", "∫", "integrate")):
#                     expr = cleaned.replace("integrate", "").strip()
#                     ctype, steps, result = solve_calculus("integrate " + expr)
#
#                 elif cleaned.startswith(("d/dx", "d/dy", "diff")):
#                     expr = cleaned.replace("d/dx", "").replace("d/dy", "").replace("diff", "").strip()
#                     ctype, steps, result = solve_calculus("d/dx " + expr)
#
#                 else:
#                     ctype, steps, result = solve_calculus(cleaned)
#
#                 return jsonify({
#                     "type": ctype,
#                     "category": category,
#                     "steps": steps,
#                     "final_answer": str(result)
#                 })
#             except Exception:
#                 return jsonify({
#                     "type": "Invalid Input",
#                     "message": "Could not parse the calculus expression"
#                 })
#
#         if category in ["algebra", "equation", "quadratic"] or "=" in cleaned:
#             try:
#                 steps, answer = solve_quadratic_steps(cleaned)
#
#                 return jsonify({
#                     "type": "Equation",
#                     "category": category,
#                     "steps": [str(s) for s in steps],
#                     "final_answer": str(answer)
#                 })
#
#             except Exception:
#                 return jsonify({
#                     "type": "Invalid Equation",
#                     "message": "Could not solve equation"
#                 })
#
#         try:
#             steps, answer = solve_expression_steps(cleaned)
#
#             return jsonify({
#                 "type": "Expression",
#                 "category": category,
#                 "steps": [str(s) for s in steps],
#                 "final_answer": str(answer)
#             })
#
#         except Exception:
#             return jsonify({
#                 "type": "Invalid Expression",
#                 "message": "Could not parse expression"
#             })
#
#     except Exception as e:
#         print("SERVER ERROR:", e)
#
#         return jsonify({
#             "type": "Server Error",
#             "message": "Something went wrong while processing the request"
#         }), 500
#
# @app.route("/solve-image", methods=["POST"])
# def solve_image():
#     return jsonify({
#         "status": "Image solver coming soon"
#     })
#
# if __name__ == "__main__":
#     app.run(debug=True)
import fasttext
from flask import Flask, request, jsonify
from flask_cors import CORS
from solver.calculus_solver import solve_calculus
from solver.clean_math import clean_expression
from solver.step_solver import (
    solve_quadratic_steps,
    solve_expression_steps
)
try:
    detector_model = fasttext.load_model("models/detector.bin")
    classifier_model = fasttext.load_model("models/classifier.bin")
    print("Models loaded successfully")
except Exception as e:
    print(f"Error loading models: {e}")
    detector_model = None
    classifier_model = None

def light_cleaner(text):# Light cleaner remove whitespace and lower text
    text = text.lower().strip()
    text = " ".join(text.split())# Separate each text than join them together
    return text

def analyze_input(text):
    if detector_model is None:
        return {
            "is_math": True,
            "category": "unknown", # If models aren't loaded
            "confidence": 0.5
        }

    label, conf = detector_model.predict(text)# Check if the input is even math

    if conf[0] < 0.85 or label[0] == "__label__notmath":
        return {
            "is_math": False,
            "category": None,
            "confidence": float(conf[0])
        }

    if classifier_model is None:
        return {
            "is_math": True,
            "category": "unknown",
            "confidence": float(conf[0])
        }

    category, conf2 = classifier_model.predict(text)
    return {
        "is_math": True,
        "category": category[0].replace("__label__", ""),
        "confidence": float(conf2[0])
    }
app = Flask(__name__)
CORS(app)  # Enable CORS for Flutter requests

@app.route("/", methods=["GET"])
def home():
    # Check if the both front end and back end properly responding
    return jsonify({
        "status": "ok",
        "message": "Flask API is running"
    })


@app.route("/solve-text", methods=["POST", "OPTIONS"])
def solve_text():
    """
    Alternative endpoint (for backward compatibility)
    Same as /solve but accepts 'input' parameter instead of 'problem'
    """
    # Handle CORS(Cross Origin Resource Sharing) preflight
    if request.method == 'OPTIONS':
        return '', 204

    try:
        data = request.get_json()
        print(" Received request:", data)

        # Convert 'input' to 'problem'
        if data and "input" in data:
            data["problem"] = data.pop("input")

        # Validate input has been received by back end
        if not data or "problem" not in data:
            return jsonify({
                "success": False,
                "category": None,
                "solution": None,
                "steps": [],
                "error": "No problem provided"
            }), 400

        raw = data["problem"].strip().lower()

        # Check input length
        if len(raw) > 300:
            return jsonify({
                "success": False,
                "category": None,
                "solution": None,
                "steps": [],
                "error": "Input too long (max 300 characters)"
            }), 400

        # Analyze input
        analysis = analyze_input(raw)
        print(" AI Analysis:", analysis)

        # Check for calculus keywords (override model if needed)
        calculus_keywords = ["derivative", "differentiate", "d/dx", "d/dy",
                             "integral", "integrate", "∫", "diff"]
        if any(keyword in raw for keyword in calculus_keywords):
            analysis["category"] = "calculus"# if keyword found in text override them even though model is detecting something else

        # Check if it's a math problem
        if not analysis["is_math"]:
            return jsonify({
                "success": False,
                "category": None,
                "solution": None,
                "steps": [],
                "error": "Input is not a math problem"
            }), 400

        # Clean expression
        ai_input = light_cleaner(raw)# Remove spaces and lowercase all the letters
        cleaned = clean_expression(ai_input)# Properly clean the text such as replacing many letters example ** to ^ and etc
        print(" Cleaned:", cleaned)

        category = analysis["category"]

        is_calculus_expr = cleaned.startswith(("d/dx", "d/dy", "int", "∫", "integrate", "diff"))
        if is_calculus_expr or category in ["calculus", "derivative", "integral"]:
            try:
                if cleaned.startswith(("int", "∫", "integrate")):
                    expr = cleaned.replace("integrate", "").strip()
                    ctype, steps, result = solve_calculus("integrate " + expr)
                elif cleaned.startswith(("d/dx", "d/dy", "diff")):
                    expr = cleaned.replace("d/dx", "").replace("d/dy", "").replace("diff", "").strip()
                    ctype, steps, result = solve_calculus("d/dx " + expr)
                else:
                    ctype, steps, result = solve_calculus(cleaned)

                return jsonify({
                    "success": True,
                    "category": category,
                    "solution": str(result),
                    "steps": steps,
                    "error": None
                })
            except Exception as e:
                print(f"Calculus error: {e}")
                return jsonify({
                    "success": False,
                    "category": category,
                    "solution": None,
                    "steps": [],
                    "error": "Could not parse calculus expression"
                }), 400

        if category in ["algebra", "equation", "quadratic"] or "=" in cleaned:
            try:
                steps, answer = solve_quadratic_steps(cleaned)
                return jsonify({
                    "success": True,
                    "category": category,
                    "solution": str(answer),
                    "steps": [str(s) for s in steps],
                    "error": None
                })
            except Exception as e:
                print(f"Equation error: {e}")
                return jsonify({
                    "success": False,
                    "category": category,
                    "solution": None,
                    "steps": [],
                    "error": "Could not solve equation"
                }), 400
        try:
            steps, answer = solve_expression_steps(cleaned)
            return jsonify({
                "success": True,
                "category": category,
                "solution": str(answer),
                "steps": [str(s) for s in steps],
                "error": None
            })
        except Exception as e:
            print(f"Expression error: {e}")
            return jsonify({
                "success": False,
                "category": category,
                "solution": None,
                "steps": [],
                "error": "Could not parse expression"
            }), 400

    except Exception as e:
        print(f"Server error: {e}")
        return jsonify({
            "success": False,
            "category": None,
            "solution": None,
            "steps": [],
            "error": "Server error processing request"
        }), 500


@app.route("/detect-category", methods=["POST", "OPTIONS"])
def detect_category():
    """
    Endpoint to just detect category without solving

    Request: {"problem": "d/dx(x^2)"}
    Response: {"category": "calculus"}
    """
    if request.method == 'OPTIONS':
        return '', 204

    try:
        data = request.get_json()

        if not data or "problem" not in data:
            return jsonify({
                "category": "unknown",
                "error": "No problem provided"
            }), 400

        problem = data["problem"].lower()
        analysis = analyze_input(problem)

        # Check for calculus keywords
        calculus_keywords = ["derivative", "differentiate", "d/dx", "d/dy",
                             "integral", "integrate", "∫"]
        if any(keyword in problem for keyword in calculus_keywords):
            analysis["category"] = "calculus"

        return jsonify({
            "category": analysis.get("category", "unknown")
        })

    except Exception as e:
        return jsonify({
            "category": "unknown",
            "error": str(e)
        }), 400


@app.route("/solve-image", methods=["POST", "OPTIONS"])
def solve_image():
    """Image solving endpoint (coming soon)"""
    if request.method == 'OPTIONS':
        return '', 204

    return jsonify({
        "success": False,
        "error": "Image solver coming soon"
    }), 501

if __name__ == "__main__":
    print("=" * 60)
    print(" Starting Flask AI Solver Backend")
    print("=" * 60)
    print("CORS enabled")
    print("Endpoints available:")
    print("   - GET  /")
    print("   - POST /solve-text (expects 'input' parameter)")
    print("   - POST /detect-category (expects 'problem' parameter)")
    print("   - POST /solve-image (coming soon)")
    print("=" * 60)
    app.run(debug=True, port=5000)