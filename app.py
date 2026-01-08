from flask import Flask, render_template, request
from datetime import datetime

app = Flask(__name__)

@app.route("/")
def formulario():
    return render_template("form.html")

@app.route("/resumo", methods=["POST"])
def resumo():
    data_ida_str = request.form.get("data_ida")
    data_volta_str = request.form.get("data_volta")

    dias = None
    if data_ida_str and data_volta_str:
        data_ida = datetime.strptime(data_ida_str, "%Y-%m-%d")
        data_volta = datetime.strptime(data_volta_str, "%Y-%m-%d")
        dias = (data_volta - data_ida).days

    dados = {
        "nome": request.form.get("nome"),
        "whatsapp": request.form.get("whatsapp"),
        "email": request.form.get("email"),
        "destino": request.form.get("destino"),
        "data_ida": data_ida_str,
        "data_volta": data_volta_str,
        "dias": dias,
        "pessoas": request.form.get("pessoas"),
        "orcamento": request.form.get("orcamento"),
        "passaporte": request.form.get("passaporte"),
        "tipo": request.form.get("tipo")
    }

    return render_template("resumo.html", dados=dados)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

