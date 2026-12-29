from base64 import b64encode

from flask import Flask, render_template, request

from qr_core import TIPOS, gerar_png, montar_dados

app = Flask(__name__, static_folder="public", static_url_path="")


@app.route("/", methods=["GET", "POST"])
def index():
    tipo = request.form.get("tipo", "Link")
    conteudo = request.form.get("conteudo", "")
    imagem = erro = None

    if request.method == "POST":
        try:
            if len(conteudo) > 1000:
                raise ValueError("Text is too long (1000 characters max).")
            dados = montar_dados(tipo, conteudo, request.form.get("senha", "")[:100])
            imagem = b64encode(gerar_png(dados)).decode()
        except ValueError as e:
            erro = str(e)

    return render_template(
        "index.html", tipos=TIPOS, tipo=tipo, conteudo=conteudo, imagem=imagem, erro=erro
    )


if __name__ == "__main__":
    app.run(debug=True)
