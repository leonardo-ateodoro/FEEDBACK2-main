from flask import Flask, redirect, render_template, request

app = Flask(__name__)
app.secret_key = "banana"
lista_de_comentario = []

@app.route("/")
def pagina_principal():
    return render_template("principal.html")

@app.route("/sobre", methods=["GET"])
def pagina_sobre():
    return render_template("sobre.html")

@app.route("/login", methods=["GET"])
def pagina_login():
    return render_template("login.html")

@app.route("/login", methods=["POST"])
def login_post():
    usuario = request.form.get("usuario")
    senha = request.form.get("senha")

    if usuario == "godofredo" and senha == "alexlindao":
        return "Você acessou a página restrita"
    else:
        return render_template("login.html",erro = "Acesso Negado!")


@app.route("/comentario", methods=["GET"])
def pagina_comentario():
    return render_template("comentario.html", lista_de_comentario = lista_de_comentario)


@app.route("/adicionar_comentario", methods=["POST"])
def adicionar_comentario():
    comentario = request.form.get("comentario")
    lista_de_comentario.append(comentario)
    print(lista_de_comentario)
    return redirect("/comentario")


app.run(debug=True)