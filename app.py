from flask import Flask, render_template

app = Flask(__name__)
@app.route("/")
def home():
    mensagem = "Olá! Esta mensagem veio diretamento do python!"
    return render_template("index.html", texto=mensagem)
if __name__ == "__main__":
    app.run(debug=True)