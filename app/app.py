from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/')
def home():
    return jsonify({"message": "Healthcare API is running"})

@app.route('/patient')
def patient():
    data = {
        "name": "John Doe",
        "age": 45,
        "condition": "Diabetes",
        "treatment": "Insulin therapy"
    }
    return jsonify(data)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
