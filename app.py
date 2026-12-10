from datetime import datetime
from jinja2 import Template
from xhtml2pdf import pisa
import streamlit as st

DIAS = ["segunda-feira", "terça-feira", "quarta-feira", "quinta-feira",
        "sexta-feira", "sábado", "domingo"]
MESES = ["Janeiro", "Fevereiro", "Março", "Abril", "Maio", "Junho", "Julho",
         "Agosto", "Setembro", "Outubro", "Novembro", "Dezembro"]


def data_extenso(d):
    return f"{DIAS[d.weekday()]}, {d.day:02d} de {MESES[d.month - 1]} de {d.year}"


def gerar_pdf(dados, saida):
    html = Template(
        open("contrato.html", encoding="utf-8").read()).render(**dados)
    with open(saida, "wb") as f:
        pisa.CreatePDF(html, dest=f, path=".")


st.title("Gerador de Licenças")

nome = st.text_input("Nome do licenciado")
pais = st.text_input("País do licenciado")
beat = st.text_input("Nome do beat")
valor = st.text_input("Valor (R$)", "150")

if st.button("Gerar contrato"):
    if not (nome and pais and beat and valor):
        st.error("Preenche todos os campos.")
    else:
        hoje = datetime.now()
        dados = {
            "licenciado": nome,
            "pais": pais,
            "composicao": beat,
            "valor": valor,
            "data_extenso": data_extenso(hoje),
            "data_curta": hoje.strftime("%d/%m/%Y"),
        }
        saida = f"Licenca_{beat}_{nome}.pdf".replace(" ", "_")
        gerar_pdf(dados, saida)
        st.success(f"PDF gerado: {saida}")
        with open(saida, "rb") as f:
            st.download_button("Descarregar PDF", f, file_name=saida)
