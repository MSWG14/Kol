import streamlit as st
import pandas as pd

#Seiten---------------------------------------------------------------------------------------------------------------------------------

st.set_page_config(page_title="Komplexe Zahlen – Lern-App", layout="centered")

if "seite" not in st.session_state:
    st.session_state.seite = "Home"

def gehe_zu(ziel):
    st.session_state.seite = ziel
    st.rerun()

if st.session_state.seite != "Home":
    if st.button("← Zurück zum Home-Menü"):
        gehe_zu("Home")
    st.divider()

if st.session_state.seite == "Home":
    st.title("Home – Komplexe Zahlen")
    st.write("Wähle einen Bereich aus, um zu starten:")

    col1, col2, col3 = st.columns(3)
    with col1:
        if st.button("Rechner", use_container_width=True):
            gehe_zu("Rechner")
    with col2:
        if st.button("Grafik Menü", use_container_width=True):
            gehe_zu("Grafik Menü")
    with col3:
        if st.button("Mathe Wiki", use_container_width=True):
            gehe_zu("Mathe Wiki")

elif st.session_state.seite == "Rechner":                                       #Rechner Seite
    st.title("Rechner für komplexe Zahlen")
    a = st.number_input("Realteil (a)", value=3.0)
    b = st.number_input("Imaginärteil (b)", value=4.0)
    z = complex(a, b)
    st.write(f"Zahl: **{a} + {b}i**")
    st.write(f"Betrag |z|: **{abs(z):.2f}**")

elif st.session_state.seite == "Grafik Menü":                                   #Grafik Menü
    st.title("Grafik Menü – Gaußsche Zahlenebene")
    st.write("Hier kommt später die Darstellung von Punkten und Vektoren in der Gaußschen Ebene hin.")

elif st.session_state.seite == "Mathe Wiki":                                    #Mathe Wiki
    st.title("Mathe Wiki – Formeln & Herleitungen")
    st.write("Hier kommen später Formeln, Herleitungen (z. B. Eulersche Formel) und Beispiele hin.")
    wiki_begriffe = {                                                           #Liste der Begriffe
    "Imaginäre Einheit": (
            "Die imaginäre Einheit i ist definiert durch i² = -1. "
            "Damit lassen sich Gleichungen wie x² + 1 = 0 lösen, die in den reellen Zahlen keine Lösung haben."
        ),
        "Kartesische Form": (
            "Eine komplexe Zahl z wird in der Normalform (kartesischen Form) als z = a + bi geschrieben. "
            "Dabei ist a der Realteil und b der Imaginärteil."
        ),
        "Komplex konjugierte Zahl": (
            "Zu z = a + bi lautet die komplex konjugierte Zahl z* = a - bi. "
            "Geometrisch entspricht das einer Spiegelung an der reellen Achse."
        ),
        "Betrag": (
            "Der Betrag |z| = r beschreibt den Abstand des Punktes (a, b) vom Ursprung in der Gaußschen Ebene: "
            "r = √(a² + b²)."
        ),
        "Argument": (
            "Das Argument φ ist der Winkel zwischen der positiven reellen Achse und dem Ortsvektor von z "
            "(gegen den Uhrzeigersinn gemessen)."
        ),
        "Polarform": (
            "Darstellung einer komplexen Zahl über Betrag r und Winkel φ: z = r · (cos(φ) + i · sin(φ))."
        ),
        "Eulersche Formel": (
            "Verbindet Exponentialfunktion und Trigonometrie: e^(i·φ) = cos(φ) + i · sin(φ). "
            "Daraus folgt die Exponentialform z = r · e^(i·φ)."
        ),
        "Gaußsche Zahlenebene": (
            "Zweidimensionale Ebene zur Darstellung komplexer Zahlen: waagerechte Achse = Realteil, "
            "senkrechte Achse = Imaginärteil."
        ), 
    }
    if "aktiver_begriff" not in st.session_state:
        st.session_state.aktiver_begriff = None

    st.header("Mathe Wiki – Begriffe & Erklärungen")


    if st.session_state.aktiver_begriff is not None:
        begriff = st.session_state.aktiver_begriff

        if st.button("← Zurück zur alphabetischen Begriffsliste"):
            st.session_state.aktiver_begriff = None
            st.rerun()

        st.subheader(begriff)
        st.write(wiki_begriffe[begriff])


    else:                                                                       #Begriffe nach alphabet sortieren
        sortierte_begriffe = sorted(wiki_begriffe.keys(), key=str.lower)

        tabelle_wiki = pd.DataFrame({
            "Nr.": range(1, len(sortierte_begriffe) + 1),
            "Begriff": sortierte_begriffe,
        })

        st.write("Klicke links auf eine Zeile, um die Seite des Begriffs zu öffnen:")

        auswahl = st.dataframe(
            tabelle_wiki,
            hide_index=True,
            use_container_width=False,
            on_select="rerun",
            selection_mode="single-row",
        )

        zeilen = auswahl.selection.rows
        if zeilen:
            gewaehlter_begriff = sortierte_begriffe[zeilen[0]]
            st.session_state.aktiver_begriff = gewaehlter_begriff
            st.rerun()

#bis hier Seiten -------------------------------------------------------------------------------------------------------------------------


st.title("Komplexe Zahlen – Lern-App")
st.write("Willkommen in meinem KOL-Projekt!")

real = st.number_input("Realteil (a)", value=0)
imag = st.number_input("Imaginärteil (b)", value=0)

z = complex(real, imag)
st.write(f"Deine komplexe Zahl: **{real} + {imag}i**")
st.write(f"Betrag |z|: **{abs(z):.2f}**")