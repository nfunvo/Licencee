from datetime import datetime
from jinja2 import Template
from weasyprint import HTML
import streamlit as st
import base64
from pathlib import Path

LICENCAS = {
    "Basic": {
        "min": 105, "max": 105, "exclusiva": False,
        "copias": "50.500", "videoclipes": "1", "views": "50.000", "radios": "1",
    },
    "Premium": {
        "min": 150, "max": 150, "exclusiva": False,
        "copias": "1.000.000", "videoclipes": "1", "views": "1.000.000", "radios": "2",
    },
    "Unlimited": {
        "min": 300, "max": 300, "exclusiva": False,
        "copias": "Ilimitado", "videoclipes": "1", "views": "Ilimitado", "radios": "3",
    },
    "Exclusiva": {
        "min": 450, "max": None, "exclusiva": True,
        "copias": "Ilimitado", "videoclipes": "Ilimitado", "views": "Ilimitado", "radios": "Ilimitado",
    },
    "Exclusivo por encomenda": {
        "min": 250, "max": 300, "exclusiva": True,
        "copias": "Ilimitado", "videoclipes": "Ilimitado", "views": "Ilimitado", "radios": "Ilimitado",
    },
}

PASTA = Path(__file__).parent
PASTA_SAIDA = PASTA / "output"

DIAS = ["segunda-feira", "terça-feira", "quarta-feira", "quinta-feira",
        "sexta-feira", "sábado", "domingo"]
MESES = ["Janeiro", "Fevereiro", "Março", "Abril", "Maio", "Junho", "Julho",
         "Agosto", "Setembro", "Outubro", "Novembro", "Dezembro"]


def assinatura_b64():
    return base64.b64encode((PASTA / "assinatura.png").read_bytes()).decode()


def data_extenso(d):
    return f"{DIAS[d.weekday()]}, {d.day:02d} de {MESES[d.month - 1]} de {d.year}"


def gerar_pdf(dados, saida):
    PASTA_SAIDA.mkdir(exist_ok=True)
    dados["assinatura_b64"] = assinatura_b64()
    html = Template(
        (PASTA / "contrato.html").read_text(encoding="utf-8")).render(**dados)
    HTML(string=html).write_pdf(saida)


st.title("Gerador de Licenças")

nome = st.text_input("Nome do licenciado")
pais = st.text_input("País do licenciado")
beat = st.text_input("Nome do beat")
tipo = st.selectbox("Tipo de licença", list(LICENCAS))
lic = LICENCAS[tipo]

if lic["min"] == lic["max"]:
    valor = lic["min"]
    st.write(f"Valor: R$ {valor}")
else:
    valor = st.number_input("Valor (R$)", min_value=lic["min"],
                            max_value=lic["max"], value=lic["min"],
                            step=10, key=tipo)

if st.button("Gerar contrato"):
    if not (nome and pais and beat and valor):
        st.error("Preenche todos os campos.")
    else:
        hoje = datetime.now()
        dados = {
            "licenciado": nome,
            "pais": pais,
            "composicao": beat,
            "tipo": tipo,
            "lic": lic,
            "valor": valor,
            "data_extenso": data_extenso(hoje),
            "data_curta": hoje.strftime("%d/%m/%Y"),
        }
        saida = PASTA_SAIDA / \
            f"Licenca_{tipo}_{beat}_{nome}.pdf".replace(" ", "_")
        gerar_pdf(dados, saida)
        st.success(f"PDF gerado: {saida}")
        with open(saida, "rb") as f:
            st.download_button("Descarregar PDF", f, file_name=saida.name)
