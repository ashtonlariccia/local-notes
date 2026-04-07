from flask import Flask, request, render_template
import os

NOTES_FILE = os.path.join(os.path.dirname(__file__), "notes.txt")

app = Flask(__name__)

if not os.path.exists(NOTES_FILE):
    with open(NOTES_FILE, 'w') as file:
        file.write("")

@app.route('/')
def main():
    return render_template('index.html')

@app.route('/api/notes', methods = ["GET"])
def get():
    with open(NOTES_FILE, "r") as file:
        data = file.read()
        return data

@app.route('/api/notes', methods = ["POST"])
def post():
    text = request.get_json()["text"]
    with open(NOTES_FILE, "w") as file:
        file.write(text)
    return text


if __name__ == "__main__":
    app.run(port = 5004, host = "0.0.0.0")