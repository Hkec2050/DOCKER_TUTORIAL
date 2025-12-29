from flask import Flask

app = Flask(__name__)
@app.route('/')
def home():
    return "Hello, Flask app running in docker!"

@app.route('/about')
def about():
    return "About Page of flask app running in docker!"

@app.route('/contact')
def contact():
    return "Contact Page of flask app running in docker!"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)