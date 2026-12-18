import streamlit as st

st.title("Komplexe Zahlen – Lern-App")
st.write("Willkommen in meinem KOL-Projekt!")

real = st.number_input("Realteil (a)", value=3.0)
imag = st.number_input("Imaginärteil (b)", value=4.0)

z = complex(real, imag)
st.write(f"Deine komplexe Zahl: **{real} + {imag}i**")
st.write(f"Betrag |z|: **{abs(z):.2f}**")