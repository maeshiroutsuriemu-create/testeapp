import streamlit as st

st.set_page_config(page_title="Calculadora Web", layout="centered")

st.title("🧮 Calculadora Web TESTES Maeshiro")

# Entradas
num1 = st.number_input("Digite o primeiro número:")
num2 = st.number_input("Digite o segundo número:")

# Botões e lógica
if st.button("➕ Somar"):
    st.success(f"Resultado: {num1 + num2}")

if st.button("➖ Subtrair"):
    st.success(f"Resultado: {num1 - num2}")

if st.button("✖ Multiplicar"):
    st.success(f"Resultado: {num1 * num2}")

if st.button("➗ Dividir"):
    if num2 != 0:
        st.success(f"Resultado: {num1 / num2}")
    else:
        st.error("❌ Divisão por zero não é permitida.")
