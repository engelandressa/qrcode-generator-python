"""QR Code logic, without any interface."""
from io import BytesIO

import qrcode

TIPOS = ["Link", "Text", "Phone", "Email", "Wi-Fi"]


def escapar_wifi(valor):
    # Special characters need a "\" in the Wi-Fi format
    for c in ['\\', ';', ',', ':', '"']:
        valor = valor.replace(c, "\\" + c)
    return valor


def montar_dados(tipo, conteudo, senha=""):
    conteudo = conteudo.strip()
    if not conteudo:
        raise ValueError("Please fill in the field!")

    if tipo == "Wi-Fi":
        if not senha:
            raise ValueError("Please enter the Wi-Fi password!")
        return f"WIFI:T:WPA;S:{escapar_wifi(conteudo)};P:{escapar_wifi(senha)};;"
    if tipo == "Phone":
        return f"tel:{conteudo}"
    if tipo == "Email":
        return f"mailto:{conteudo}"
    return conteudo


def gerar_png(dados):
    """Builds the PNG in memory (Vercel does not allow saving files in the project)."""
    buffer = BytesIO()
    qrcode.make(dados).save(buffer, format="PNG")
    return buffer.getvalue()
