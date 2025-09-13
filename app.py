import math
from flask import Flask, render_template, request, jsonify

# Initialize the Flask application
app = Flask(__name__)

# This is the main route that displays the calculator web page
@app.route('/')
def index():
    # Flask will look for index.html in the 'templates' folder
    return render_template('index.html')

# This route handles the calculation logic
@app.route('/calculate', methods=['POST'])
def calculate():
    try:
        data = request.get_json()
        expression = data['expression']
        
        # This is a safe way to evaluate a mathematical expression.
        # It only allows numbers and a specific set of math functions.
        # Never use eval() on its own with untrusted user input!
        allowed_names = {k: v for k, v in math.__dict__.items() if not k.startswith("__")}
        
        # Add degree-to-radian conversions for trig functions for convenience
        allowed_names['sin'] = lambda deg: math.sin(math.radians(deg))
        allowed_names['cos'] = lambda deg: math.cos(math.radians(deg))
        allowed_names['tan'] = lambda deg: math.tan(math.radians(deg))

        result = eval(expression, {"__builtins__": {}}, allowed_names)
        
        return jsonify({'result': result})

    except Exception as e:
        # If there's an error in the calculation, send back an error message
        return jsonify({'result': 'Error'})

# This allows you to run the app directly
if __name__ == '__main__':
    app.run(debug=True)
