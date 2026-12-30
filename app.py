from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Hello! Jenkins CI/CD Pipeline is Working now !"

@app.route("/about")
def about():
    return "Welcome to our Jenkins CI/CD Practical!"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)