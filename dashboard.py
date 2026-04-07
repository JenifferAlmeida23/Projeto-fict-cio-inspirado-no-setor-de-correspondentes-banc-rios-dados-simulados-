import streamlit as st
from minerador import MineradorDados

# Criar minerador
minerador = MineradorDados("vendas.csv", "clientes.csv", "cursos.csv")

# Processar dados
minerador.tratar_dados()
df = minerador.integrar_dados()
metricas = minerador.gerar_metricas()

# Interface
st.title("📊 Dashboard ANEC")

st.subheader("Vendas por curso")
st.bar_chart(metricas["total_curso"])

st.subheader("Clientes que mais compram")
st.bar_chart(metricas["total_cliente"])

st.subheader("Tabela completa")
st.dataframe(df)