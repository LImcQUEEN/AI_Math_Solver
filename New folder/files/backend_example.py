"""
Flask Backend for Math Textbook App
Handles equation solving and OCR for image-based math problems
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
import os
from werkzeug.utils import secure_filename
import sympy as sp
from sympy.parsing.sympy_parser import parse_expr, standard_transformations, implicit_multiplication_application
import pytesseract
from PIL import Image
import io
import logging

app = Flask(__name__)
CORS(app)

# Configuration
UPLOAD_FOLDER = 'uploads'
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}
MAX_FILE_SIZE = 10 * 1024 * 1024  # 10MB

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = MAX_FILE_SIZE

# Create upload folder if it doesn't exist
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# In-memory storage for history (use database in production)
solving_history = []


def allowed_file(filename):
    """Check if file extension is allowed"""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


def solve_equation_symbolic(equation_str):
    """
    Solve an equation using SymPy
    Supports formats like: 2*x + 3 = 7, x**2 - 5*x + 6 = 0
    """
    try:
        # Parse the equation string
        # Split by '=' to get left and right sides
        if '=' not in equation_str:
            return {'error': 'Invalid equation format. Use "=" to separate sides.'}
        
        left_str, right_str = equation_str.split('=', 1)
        left_str = left_str.strip()
        right_str = right_str.strip()
        
        # Transform input to standard mathematical notation
        transformations = standard_transformations + (implicit_multiplication_application,)
        
        # Parse both sides
        left = parse_expr(left_str, transformations=transformations)
        right = parse_expr(right_str, transformations=transformations)
        
        # Create equation: left - right = 0
        equation = sp.Eq(left, right)
        
        # Find variables to solve for
        variables = list(equation.free_symbols)
        
        if not variables:
            return {'error': 'No variables found in equation'}
        
        # Solve for the first variable
        var = variables[0]
        solutions = sp.solve(equation, var)
        
        # Format solutions
        if not solutions:
            return {'solution': 'No real solutions found'}
        
        # Convert solutions to readable format
        solution_strs = []
        for sol in solutions:
            # Try to convert to float if possible
            try:
                float_val = float(sol)
                solution_strs.append(f"{var} = {float_val:.4f}")
            except (TypeError, ValueError):
                # Keep symbolic form
                solution_strs.append(f"{var} = {sol}")
        
        return {
            'solution': ', '.join(solution_strs),
            'variables': [str(v) for v in variables],
            'num_solutions': len(solutions)
        }
    
    except Exception as e:
        logger.error(f"Error solving equation: {str(e)}")
        return {'error': f'Could not solve equation: {str(e)}'}


def extract_equation_from_image(image_path):
    """
    Extract text from image using OCR (Tesseract)
    Requires: pip install pytesseract pillow
    And: sudo apt-get install tesseract-ocr (on Linux)
    """
    try:
        # Open image
        img = Image.open(image_path)
        
        # Optional: preprocess image for better OCR
        # You can add image preprocessing here (resize, blur, threshold, etc.)
        
        # Extract text using Tesseract
        extracted_text = pytesseract.image_to_string(img)
        
        if not extracted_text.strip():
            return {'error': 'No text found in image'}
        
        # Clean up extracted text (remove extra whitespace and newlines)
        cleaned_text = ' '.join(extracted_text.split())
        
        return {
            'extracted_text': cleaned_text,
            'success': True
        }
    
    except Exception as e:
        logger.error(f"Error extracting text from image: {str(e)}")
        return {'error': f'OCR error: {str(e)}'}


@app.route('/api/solve', methods=['POST'])
def solve():
    """
    Solve a text equation
    Expected JSON: {'equation': '2*x + 3 = 7'}
    """
    try:
        data = request.get_json()
        
        if not data or 'equation' not in data:
            return jsonify({'error': 'No equation provided'}), 400
        
        equation = data['equation'].strip()
        
        if not equation:
            return jsonify({'error': 'Equation cannot be empty'}), 400
        
        # Solve the equation
        result = solve_equation_symbolic(equation)
        
        # Add to history
        solving_history.append({
            'type': 'text',
            'equation': equation,
            'result': result,
            'timestamp': str(sp.Pow)  # Use current timestamp
        })
        
        return jsonify(result), 200
    
    except Exception as e:
        logger.error(f"Error in /api/solve: {str(e)}")
        return jsonify({'error': 'Internal server error'}), 500


@app.route('/api/solve-image', methods=['POST'])
def solve_image():
    """
    Solve an equation from an image
    Expects multipart form-data with 'image' file
    """
    try:
        # Check if image was provided
        if 'image' not in request.files:
            return jsonify({'error': 'No image provided'}), 400
        
        file = request.files['image']
        
        if file.filename == '':
            return jsonify({'error': 'No image selected'}), 400
        
        if not allowed_file(file.filename):
            return jsonify({'error': 'Invalid file type. Allowed: png, jpg, jpeg, gif'}), 400
        
        # Save the uploaded file temporarily
        filename = secure_filename(file.filename)
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)
        
        try:
            # Extract text from image
            ocr_result = extract_equation_from_image(filepath)
            
            if 'error' in ocr_result:
                return jsonify(ocr_result), 400
            
            extracted_equation = ocr_result['extracted_text']
            
            # Try to solve the extracted equation
            solve_result = solve_equation_symbolic(extracted_equation)
            
            # Add to history
            solving_history.append({
                'type': 'image',
                'extracted_equation': extracted_equation,
                'filename': filename,
                'result': solve_result,
                'timestamp': str(sp.Pow)
            })
            
            return jsonify({
                'equation': extracted_equation,
                'solution': solve_result.get('solution', 'Unable to solve'),
                'error': solve_result.get('error', None)
            }), 200
        
        finally:
            # Clean up uploaded file
            if os.path.exists(filepath):
                os.remove(filepath)
    
    except Exception as e:
        logger.error(f"Error in /api/solve-image: {str(e)}")
        return jsonify({'error': 'Internal server error'}), 500


@app.route('/api/history', methods=['GET'])
def get_history():
    """Get solving history"""
    return jsonify(solving_history), 200


@app.route('/api/history', methods=['DELETE'])
def clear_history():
    """Clear solving history"""
    global solving_history
    solving_history = []
    return jsonify({'message': 'History cleared'}), 200


@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({'status': 'healthy', 'message': 'Backend is running'}), 200


@app.errorhandler(413)
def request_entity_too_large(error):
    """Handle file too large error"""
    return jsonify({'error': 'File is too large. Maximum size: 10MB'}), 413


@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return jsonify({'error': 'Endpoint not found'}), 404


@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors"""
    logger.error(f"Internal error: {str(error)}")
    return jsonify({'error': 'Internal server error'}), 500


if __name__ == '__main__':
    # Development server - use production server in production
    app.run(
        host='0.0.0.0',  # Listen on all interfaces
        port=5000,
        debug=True,
        use_reloader=True
    )
