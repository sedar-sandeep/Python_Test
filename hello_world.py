from flask import Flask

# Create a Flask application instance
app = Flask(__name__)

# Define a route that returns "Hello World" when accessed
@app.route('/')
def hello_world():
    return '<h1>Hello World!</h1><p>This is a Python web application running in your browser.</p>'

# Run the application
if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)