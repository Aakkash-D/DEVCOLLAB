
from flask import Flask, request, jsonify
app = Flask(__name__)

@app.route('/analyze', methods=['POST'])
def analyze():
    return jsonify({"suggestion": "Improve variable naming and modularize logic"})

app.run(host='0.0.0.0', port=5000)
