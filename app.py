from flask import Flask, render_template, request, jsonify
import random

app = Flask(__name__)

# Generate a random number when the app starts
secret_number = random.randint(1, 100)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/guess', methods=['POST'])
def guess_number():
    global secret_number
    data = request.get_json()
    guess = int(data.get('guess', 0))

    if guess < secret_number:
        return jsonify({"result": "Too low! Try a higher number."})
    elif guess > secret_number:
        return jsonify({"result": "Too high! Try a lower number."})
    else:
        secret_number = random.randint(1, 100)  # reset for next game
        return jsonify({"result": "🎉 Correct! The number has been reset for a new round."})

if __name__ == '__main__':
    app.run(debug=True)
