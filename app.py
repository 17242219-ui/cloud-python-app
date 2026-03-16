from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Aplicação Python rodando na nuvem 🚀"

if __name__ == "__main__":
    app.run()
