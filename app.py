import streamlit as st
import pandas as pd
 
# Seiten -----------------------------------------------------------------------------------------------------------------

st.set_page_config(page_title="Komplexe Zahlen – Lern-App", layout="centered")

if "seite" not in st.session_state:
    st.session_state.seite = "Home"

if "aktiver_begriff" not in st.session_state:
    st.session_state.aktiver_begriff = None

if "wiki_suche" not in st.session_state:
    st.session_state.wiki_suche = ""

def gehe_zu(ziel):                                                                  #Seiten unterscheiden
    st.session_state.seite = ziel
    st.rerun()


if st.session_state.seite != "Home":
    if st.button("← Zurück zum Home-Menü"):
        st.session_state.aktiver_begriff = None
        gehe_zu("Home")
    st.divider()

if st.session_state.seite == "Home":
    st.title("Home – Komplexe Zahlen")
    st.write("Wähle einen Bereich aus, um zu starten:")
    st.write("Falls du mit diesem Tool noch nicht vertraut bist, solltest du dir die Anleitung durchlesen!")

    col1, col2, col3 = st.columns(3)
    with col1:
        if st.button("Rechner",icon= "📠", icon_position= "right", use_container_width=True):
            gehe_zu("Rechner")
    with col2:
        if st.button("Grafik Menü",icon= "📈", icon_position= "right",use_container_width=True):
            gehe_zu("Grafik Menü")
    with col3:
        if st.button("Mathe Wiki",icon= "🔎", icon_position= "right", use_container_width=True):
            gehe_zu("Mathe Wiki")

    if st.button("Anleitung",icon = "📜", icon_position= "right", width= "stretch"):
        gehe_zu("Anleitung")

elif st.session_state.seite == "Rechner":                                               # Rechner
    import cmath
    import math

    def polar_und_expo(zahl, name="z"):
        if zahl == 0:
            return (
                r"0 \quad (\text{Winkel }\varphi\text{ bei }0\text{ nicht definiert})",
                r"0 \quad (\text{Winkel }\varphi\text{ bei }0\text{ nicht definiert})",
            )
        r = abs(zahl)
        phi_rad = cmath.phase(zahl)
        phi_deg = math.degrees(phi_rad)
        polar_str = (
            rf"{name} = {r:.2f} \cdot \left(\cos({phi_deg:.1f}^\circ) + i\sin({phi_deg:.1f}^\circ)\right)"
        )
        expo_str = rf"{name} = {r:.2f} \cdot e^{{i \cdot {phi_rad:.2f}}}"
        return polar_str, expo_str

    st.title("Rechner für komplexe Zahlen")
    st.write("Gib zwei komplexe Zahlen $z_1$ und $z_2$ ein und wähle eine Rechenart.")

    col_z1, col_z2 = st.columns(2)
    with col_z1:
        st.subheader("Zahl $z_1$")
        a1 = st.number_input("Realteil $a_1$", value=3.0, step=0.5, key="a1")
        b1 = st.number_input("Imaginärteil $b_1$", value=4.0, step=0.5, key="b1")

    with col_z2:
        st.subheader("Zahl $z_2$")
        a2 = st.number_input("Realteil $a_2$", value=1.0, step=0.5, key="a2")
        b2 = st.number_input("Imaginärteil $b_2$", value=-2.0, step=0.5, key="b2")

    z1 = complex(a1, b1)
    z2 = complex(a2, b2)

    st.divider()

    rechenart = st.selectbox(
        "Rechenart wählen",
        [
            "Addition ($z_1 + z_2$)",
            "Subtraktion ($z_1 - z_2$)",
            "Multiplikation ($z_1 \\cdot z_2$)",
            "Division ($z_1 / z_2$)",
        ],
    )

    if rechenart.startswith("Addition"):
        ergebnis = z1 + z2
    elif rechenart.startswith("Subtraktion"):
        ergebnis = z1 - z2
    elif rechenart.startswith("Multiplikation"):
        ergebnis = z1 * z2
    else:
        if z2 == 0:
            st.error("Division durch $0 + 0i$ ist nicht definiert.")
            ergebnis = None
        else:
            ergebnis = z1 / z2

    if ergebnis is not None:
        vorzeichen = "+" if ergebnis.imag >= 0 else "-"
        st.subheader("Ergebnis")
        st.write(f"**Kartesische Form:** `{ergebnis.real:.2f} {vorzeichen} {abs(ergebnis.imag):.2f}i`")

        erg_polar, erg_expo = polar_und_expo(ergebnis, name="w")
        st.markdown("**Polarform:**")
        st.latex(erg_polar)
        st.markdown("**Exponentialform:**")
        st.latex(erg_expo)

    st.divider()
    st.subheader("Kennwerte & Formen")
    betrag_z1 = abs(z1)
    betrag_z2 = abs(z2)
    konj_z1 = z1.conjugate()
    konj_z2 = z2.conjugate()
    winkel_grad = math.degrees(cmath.phase(z1)) if z1 != 0 else 0.0
    winkel_grad_z2 = math.degrees(cmath.phase(z2)) if z2 != 0 else 0.0
    konj_vorzeichen = "+" if konj_z1.imag >= 0 else "-"
    konj_z2_vorzeichen = "+" if konj_z2.imag >= 0 else "-"

    st.write(f"**Betrag $|z_1|$:** `{betrag_z1:.2f}`")
    st.write(f"**Betrag $|z_2|$:** `{betrag_z2:.2f}`")
    st.write(f"**Konjugiert komplex $\\bar{{z}}_1$:** `{konj_z1.real:.2f} {konj_vorzeichen} {abs(konj_z1.imag):.2f}i`")
    st.write(f"**Konjugiert komplex $\\bar{{z}}_2$:** "f"`{konj_z2.real:.2f} {konj_z2_vorzeichen} {abs(konj_z2.imag):.2f}i`")
    st.write(f"**Winkel $\\varphi$ (Hauptwert):** `{winkel_grad:.1f}°`")
    st.write(f"**Winkel $\\varphi_2$ (Hauptwert):** `{winkel_grad_z2:.1f}°`")

    z1_polar, z1_expo = polar_und_expo(z1, name="z_1")
    z2_polar, z2_expo = polar_und_expo(z2, name="z_2")
    st.markdown("**Polarform von $z_1$:**")
    st.latex(z1_polar)
    st.markdown("**Polarform von $z_2$:**")
    st.latex(z2_polar)
    st.markdown("**Exponentialform von $z_1$:**")
    st.latex(z1_expo)
    st.markdown("**Exponentialform von $z_2$:**")   
    st.latex(z2_expo)

    st.divider()                                                                        
    st.subheader("Potenzen mit de Moivre ($z_1^n$)")                                    

    n = st.number_input(                                                                
        "Exponent n (ganze Zahl)",
        min_value=-10,
        max_value=10,
        value=2,
        step=1,
        key="n_moivre",
    )

    if z1 == 0 and n < 0:                                                               
        st.error("Eine negative Potenz von $0 + 0i$ ist nicht definiert.")
    elif z1 == 0 and n == 0:
        st.info("In der Schulmathematik wird $0^0$ oft als nicht definiert betrachtet.")
    else:
        potenz_erg = z1 ** n                                                            # Potenzrechnung
        r1 = abs(z1)                                                                    
        phi1_rad = cmath.phase(z1) if z1 != 0 else 0.0                                  # phi Bogenmaß
        phi1_deg = math.degrees(phi1_rad)                                               # phi Grad

        r_neu = r1 ** n                                                                 # Neuer Betrag r^n nach de Moivre
        phi_neu_deg = n * phi1_deg                                                      # Neuer Winkel n * phi in Grad

        moivre_formel = (                                                               # Formel von de Moivre mit eingesetzten Werten
            rf"z_1^{{{n}}} = {r1:.2f}^{{{n}}} \cdot \left(\cos({n} \cdot {phi1_deg:.1f}^\circ) "
            rf"+ i\sin({n} \cdot {phi1_deg:.1f}^\circ)\right) = {r_neu:.2f} \cdot "
            rf"\left(\cos({phi_neu_deg:.1f}^\circ) + i\sin({phi_neu_deg:.1f}^\circ)\right)"
        )
        st.markdown("**Schrittweise nach de Moivre:**")
        st.latex(moivre_formel)

        vorz_pot = "+" if potenz_erg.imag >= 0 else "-"                               # Vorzeichen für kartesisches Ergebnis
        st.write(
            f"- **Kartesische Form:** "
            f"`{potenz_erg.real:.2f} {vorz_pot} {abs(potenz_erg.imag):.2f}i`"
        )

        pot_polar, pot_expo = polar_und_expo(potenz_erg, name=f"z_1^{{{n}}}")          # Polar- & Exponentialform der Potenz
        st.markdown("**Polarform:**")
        st.latex(pot_polar)
        st.markdown("**Exponentialform:**")
        st.latex(pot_expo)                                                                   

    

elif st.session_state.seite == "Grafik Menü":                                           # Grafik Menü
    st.title("Grafik Menü – Gaußsche Zahlenebene")
    st.write("Hier kommt später die Darstellung von Punkten und Vektoren in der Gaußschen Ebene hin.")

elif st.session_state.seite == "Mathe Wiki":                                            # Mathe Wiki
    st.title("Mathe Wiki – Formeln & Herleitungen")

    
    wiki_begriffe = {
    "Komplexe Zahl (z)": {
        "text": r"Eine Zahl der Form $z = a + bi$ mit reellen Zahlen $a, b \in \mathbb{R}$ und der imaginären Einheit $i$. Sie erweitert die reellen Zahlen, damit jede algebraische Gleichung Lösungen besitzt.",
        "formel": r"z = a + bi \quad (a, b \in \mathbb{R},\; i^2 = -1)",
        "beispiel": r"Die Zahl $z = 3 - 2i$ hat den Realteil $3$ und den Imaginärteil $-2$.",
    },
    "Imaginäre Einheit (i)": {
        "text": r"Definiert durch $i^2 = -1$ (bzw. im Sinne der Gleichung $z^2 + 1 = 0$). Sie erlaubt das Rechnen mit Wurzeln aus negativen Zahlen.",
        "formel": r"i^2 = -1",
        "beispiel": r"Aus $z^2 + 1 = 0$ folgt $z^2 = -1$ und damit $z_1 = i$ sowie $z_2 = -i$.",
    },
    "Realteil": {
        "text": r"Der rein reelle Anteil $a$ einer komplexen Zahl $z = a + bi$. In der Gaußschen Zahlenebene entspricht er der waagerechten Achse ($x$-Achse).",
        "formel": r"\operatorname{Re}(a + bi) = a",
        "beispiel": r"Für $z = -4 + 7i$ gilt $\operatorname{Re}(z) = -4$.",
    },
    "Imaginärteil": {
        "text": r"Der reelle Faktor $b$ vor dem $i$ in $z = a + bi$ (nicht $bi$ selbst). In der Gaußschen Zahlenebene entspricht er der senkrechten Achse ($y$-Achse).",
        "formel": r"\operatorname{Im}(a + bi) = b",
        "beispiel": r"Für $z = 5 - 3i$ gilt $\operatorname{Im}(z) = -3$.",
    },
    "Rein imaginäre Zahl": {
        "text": r"Eine komplexe Zahl mit Realteil $0$ und Imaginärteil ungleich $0$. In der Gaußschen Zahlenebene liegt sie auf der imaginären Achse.",
        "formel": r"z = bi \quad (b \in \mathbb{R},\; b \neq 0)",
        "beispiel": r"Die Zahl $z = 6i$ ist rein imaginär mit $\operatorname{Re}(z) = 0$ und $\operatorname{Im}(z) = 6$.",
    },
    "Rein reelle Zahl": {
        "text": r"Eine komplexe Zahl mit Imaginärteil $0$. In der Gaußschen Zahlenebene liegt sie auf der reellen Achse.",
        "formel": r"z = a + 0i = a \quad (a \in \mathbb{R})",
        "beispiel": r"Die Zahl $z = -5 + 0i = -5$ ist eine reelle Zahl.",
    },
    "Komplexe Zahlenmenge": {
        "text": r"Die Menge aller komplexen Zahlen umfasst alle reellen Zahlen als Teilmenge und schließt diese zur Zahlenmenge $\mathbb{C}$ auf.",
        "formel": r"\mathbb{C} = \{a + bi \mid a, b \in \mathbb{R},\; i^2 = -1\}, \quad \mathbb{N} \subset \mathbb{Z} \subset \mathbb{Q} \subset \mathbb{R} \subset \mathbb{C}",
        "beispiel": r"Sowohl $4 \in \mathbb{R}$ als auch $2 + 3i \in \mathbb{C}$ gehören zu $\mathbb{C}$.",
    },
    "Gleichheit komplexer Zahlen": {
        "text": r"Zwei komplexe Zahlen sind genau dann gleich, wenn ihr Realteil und ihr Imaginärteil jeweils übereinstimmen.",
        "formel": r"a_1 + b_1 i = a_2 + b_2 i \iff a_1 = a_2 \;\text{und}\; b_1 = b_2",
        "beispiel": r"Aus $x + yi = 2 - 5i$ folgt direkt $x = 2$ und $y = -5$.",
    },
    "Null in C": {
        "text": r"Die Zahl $0 + 0i$ ist das neutrale Element der Addition: Addiert man sie zu einer komplexen Zahl, ändert sich diese nicht.",
        "formel": r"z + 0 = 0 + z = z",
        "beispiel": r"$(3 + 4i) + (0 + 0i) = 3 + 4i$.",
    },
    "Eins in C": {
        "text": r"Die Zahl $1 + 0i$ ist das neutrale Element der Multiplikation: Multipliziert man eine komplexe Zahl mit $1$, bleibt sie unverändert.",
        "formel": r"z \cdot 1 = 1 \cdot z = z",
        "beispiel": r"$(2 - i) \cdot (1 + 0i) = 2 - i$.",
    },
    "Kartesische Form": {
        "text": r"Die Darstellung $z = a + bi$ heißt Normalform oder kartesische Form. Sie eignet sich besonders gut zum Addieren und Subtrahieren.",
        "formel": r"z = a + bi \quad (a, b \in \mathbb{R})",
        "beispiel": r"$z = 1 + \sqrt{3}i$ liegt in kartesischer Form vor.",
    },
    "Gaußsche Zahlenebene": {
        "text": r"Zweidimensionale Ebene zur Veranschaulichung komplexer Zahlen. Die waagerechte Achse zeigt den Realteil, die senkrechte Achse den Imaginärteil.",
        "formel": r"z = a + bi \leftrightarrow P(a \mid b)",
        "beispiel": r"Der Zahl $z = 3 + 2i$ entspricht der Punkt $P(3 \mid 2)$ in der Ebene.",
    },
    "Ortsvektor": {
        "text": r"Der Pfeil vom Ursprung $(0 \mid 0)$ zum Punkt $(a \mid b)$ in der Gaußschen Zahlenebene. So lassen sich Addition und Subtraktion als Vektoroperationen deuten.",
        "formel": r"\vec{v} = \begin{pmatrix} a \\ b \end{pmatrix}",
        "beispiel": r"Zu $z = 2 + 5i$ gehört der Ortsvektor $\begin{pmatrix} 2 \\ 5 \end{pmatrix}$.",
    },
    "Betrag": {
        "text": r"Der Betrag gibt den Abstand der Zahl $z = a + bi$ zum Ursprung in der Gaußschen Ebene an und wird über den Satz des Pythagoras berechnet.",
        "formel": r"|z| = r = \sqrt{a^2 + b^2} \ge 0",
        "beispiel": r"Für $z = 3 + 4i$ gilt $|z| = \sqrt{3^2 + 4^2} = \sqrt{25} = 5$.",
    },
    "Argument": {
        "text": r"Das Argument ist der Winkel zwischen der positiven reellen Achse und dem Ortsvektor von $z$, meist gegen den Uhrzeigersinn gemessen.",
        "formel": r"\cos\varphi = \frac{a}{r}, \quad \sin\varphi = \frac{b}{r} \quad (r > 0)",
        "beispiel": r"Für $z = 1 + i$ gilt $r = \sqrt{2}$ und $\varphi = \frac{\pi}{4}$ (bzw. $45^\circ$).",
    },
    "Hauptwert des Arguments": {
        "text": r"Eindeutig festgelegter Winkelbereich für das Argument, meist in $(-\pi, \pi]$ oder $[0, 2\pi)$, damit jede Zahl ungleich $0$ genau einen Hauptwert besitzt.",
        "formel": r"\operatorname{Arg}(z) \in (-\pi, \pi] \quad \text{bzw.} \quad [0, 2\pi)",
        "beispiel": r"Statt $\frac{5\pi}{2}$ liegt der Winkel $\frac{\pi}{2}$ im Hauptwertbereich $[0, 2\pi)$.",
    },
    "Polarform": {
        "text": r"Darstellung einer komplexen Zahl über Betrag $r$ und Winkel $\varphi$. Besonders praktisch beim Multiplizieren, Dividieren und Potenzieren.",
        "formel": r"z = r \cdot (\cos\varphi + i\sin\varphi)",
        "beispiel": r"Mit $r = 2$ und $\varphi = \frac{\pi}{3}$ gilt $z = 2\left(\cos\frac{\pi}{3} + i\sin\frac{\pi}{3}\right) = 1 + \sqrt{3}i$.",
    },
    "Exponentialform": {
        "text": r"Kurzschreibweise mithilfe der Eulerschen Formel mit Betrag $r = |z|$ und Winkel $\varphi$. Sehr übersichtlich für Produkte, Quotienten und Potenzen.",
        "formel": r"z = r \cdot e^{i\varphi}",
        "beispiel": r"Die Zahl $z = 2e^{i\pi}$ hat den Betrag $2$ und den Winkel $\pi$, ist also gleich $-2$.",
    },
    "Bogenmaß": {
        "text": r"Winkelmaß, bei dem der Winkel über die Bogenlänge auf dem Einheitskreis angegeben wird. In der Analysis und bei $e^{i\varphi}$ ist es Standard.",
        "formel": r"\alpha_{\text{rad}} = \alpha_{\text{deg}} \cdot \frac{\pi}{180^\circ}, \quad 180^\circ = \pi, \quad 360^\circ = 2\pi",
        "beispiel": r"$90^\circ$ entsprechen im Bogenmaß $\frac{\pi}{2}$.",
    },
    "Einheitskreis": {
        "text": r"Kreis mit Radius $r = 1$ um den Ursprung in der Gaußschen Ebene. Alle Punkte auf ihm haben den Betrag $1$.",
        "formel": r"|z| = 1 \iff z = e^{i\varphi} = \cos\varphi + i\sin\varphi",
        "beispiel": r"Für $\varphi = \frac{\pi}{2}$ liegt $e^{i\frac{\pi}{2}} = i$ auf dem Einheitskreis.",
    },
    "Komplex konjugierte Zahl": {
        "text": r"Entsteht durch Vorzeichenwechsel des Imaginärteils. In der Gaußschen Zahlenebene entspricht das einer Spiegelung an der reellen Achse.",
        "formel": r"\overline{a + bi} = a - bi",
        "beispiel": r"Zu $z = 4 + 3i$ lautet die komplex konjugierte Zahl $\bar{z} = 4 - 3i$.",
    },
    "Produkt von z und z-quer": {
        "text": r"Multipliziert man eine komplexe Zahl mit ihrer komplex konjugierten Zahl, entsteht immer eine nicht-negative reelle Zahl gleich dem Quadrat des Betrags.",
        "formel": r"z \cdot \bar{z} = (a + bi)(a - bi) = a^2 + b^2 = |z|^2",
        "beispiel": r"$(3 + 4i)(3 - 4i) = 3^2 + 4^2 = 25$.",
    },
    "Addition komplexer Zahlen": {
        "text": r"Beim Addieren werden Realteile und Imaginärteile jeweils getrennt zusammengezählt. Geometrisch entspricht das der Vektoraddition.",
        "formel": r"(a + bi) + (c + di) = (a + c) + (b + d)i",
        "beispiel": r"$(2 + 3i) + (4 - i) = (2 + 4) + (3 - 1)i = 6 + 2i$.",
    },
    "Subtraktion komplexer Zahlen": {
        "text": r"Beim Subtrahieren werden Realteile und Imaginärteile jeweils getrennt voneinander abgezogen.",
        "formel": r"(a + bi) - (c + di) = (a - c) + (b - d)i",
        "beispiel": r"$(5 + 2i) - (1 + 4i) = (5 - 1) + (2 - 4)i = 4 - 2i$.",
    },
    "Multiplikation in Normalform": {
        "text": r"Man multipliziert die Klammern wie gewohnt aus und ersetzt anschließend $i^2$ durch $-1$.",
        "formel": r"(a + bi)(c + di) = (ac - bd) + (ad + bc)i",
        "beispiel": r"$(2 + 3i)(1 + 2i) = 2 + 4i + 3i + 6i^2 = 2 + 7i - 6 = -4 + 7i$.",
    },
    "Multiplikation in Polar- und Exponentialform": {
        "text": r"In Polar- oder Exponentialform werden die Beträge multipliziert und die Winkel addiert.",
        "formel": r"(r_1 e^{i\varphi_1}) \cdot (r_2 e^{i\varphi_2}) = r_1 r_2 \cdot e^{i(\varphi_1 + \varphi_2)}",
        "beispiel": r"$(2e^{i\frac{\pi}{6}}) \cdot (3e^{i\frac{\pi}{3}}) = 6e^{i\frac{\pi}{2}} = 6i$.",
    },
    "Division in Normalform": {
        "text": r"Um durch eine komplexe Zahl zu teilen, erweitert man den Bruch mit der komplex konjugierten Zahl des Nenners, sodass der Nenner reell wird.",
        "formel": r"\frac{z_1}{z_2} = \frac{z_1 \cdot \bar{z}_2}{z_2 \cdot \bar{z}_2} = \frac{z_1 \cdot \bar{z}_2}{|z_2|^2} \quad (z_2 \neq 0)",
        "beispiel": r"\frac{1 + 2i}{i} = \frac{(1 + 2i)(-i)}{i(-i)} = \frac{-i + 2}{1} = 2 - i$.",
    },
    "Division in Polar- und Exponentialform": {
        "text": r"In Polar- oder Exponentialform werden die Beträge dividiert und die Winkel subtrahiert.",
        "formel": r"\frac{r_1 e^{i\varphi_1}}{r_2 e^{i\varphi_2}} = \frac{r_1}{r_2} \cdot e^{i(\varphi_1 - \varphi_2)} \quad (r_2 > 0)",
        "beispiel": r"\frac{6e^{i\frac{2\pi}{3}}}{2e^{i\frac{\pi}{6}}} = 3e^{i\frac{\pi}{2}} = 3i$.",
    },
    "Multiplikation mit i": {
        "text": r"Die Multiplikation mit $i$ entspricht in der Gaußschen Zahlenebene einer Drehung um $90^\circ$ (bzw. $\frac{\pi}{2}$) gegen den Uhrzeigersinn um den Ursprung.",
        "formel": r"i \cdot (a + bi) = -b + ai",
        "beispiel": r"Aus $z = 1$ wird durch Multiplikation mit $i$ die Zahl $i$ (Drehung um $90^\circ$).",
    },
    "Potenzen von i": {
        "text": r"Die Potenzen von $i$ wiederholen sich alle $4$ Schritte zyklisch.",
        "formel": r"i^0 = 1, \quad i^1 = i, \quad i^2 = -1, \quad i^3 = -i, \quad i^4 = 1",
        "beispiel": r"Da $10 = 4 \cdot 2 + 2$ ist, gilt $i^{10} = (i^4)^2 \cdot i^2 = 1 \cdot (-1) = -1$.",
    },
    "Kehrwert": {
        "text": r"Zu jeder komplexen Zahl $z \neq 0$ gibt es einen Kehrwert $z^{-1}$, mit dem multipliziert man $1$ erhält.",
        "formel": r"z^{-1} = \frac{1}{z} = \frac{\bar{z}}{|z|^2} \quad (z \neq 0)",
        "beispiel": r"Für $z = 1 + i$ gilt $|z|^2 = 2$, also $z^{-1} = \frac{1 - i}{2} = 0{,}5 - 0{,}5i$.",
    },
    "Dreiecksungleichung": {
        "text": r"Der Betrag einer Summe ist höchstens so groß wie die Summe der Einzelbeträge. Anschaulich ist der direkte Weg nie länger als der Umweg.",
        "formel": r"|z_1 + z_2| \le |z_1| + |z_2|",
        "beispiel": r"Für $z_1 = 3$ und $z_2 = 4i$ gilt $|3 + 4i| = 5 \le 3 + 4 = 7$.",
    },
    "Eulersche Formel": {
        "text": r"Verbindet die komplexe Exponentialfunktion mit Kosinus und Sinus und bildet die Grundlage für die Exponentialform komplexer Zahlen.",
        "formel": r"e^{i\varphi} = \cos\varphi + i\sin\varphi",
        "beispiel": r"Für $\varphi = 0$ ergibt sich $e^{i\cdot 0} = \cos 0 + i\sin 0 = 1$.",
    },
    "Eulersche Identität": {
        "text": r"Der besondere Spezialfall $\varphi = \pi$ der Eulerschen Formel, der fünf wichtige mathematische Konstanten in einer Gleichung vereint.",
        "formel": r"e^{i\pi} + 1 = 0",
        "beispiel": r"Da $\cos\pi = -1$ und $\sin\pi = 0$, gilt $e^{i\pi} = -1$, also $e^{i\pi} + 1 = 0$.",
    },
    "Formel von de Moivre": {
        "text": r"Erleichtert das Potenzieren komplexer Zahlen in Polarform: Der Winkel wird mit dem Exponenten $n$ multipliziert.",
        "formel": r"\big(r(\cos\varphi + i\sin\varphi)\big)^n = r^n\big(\cos(n\varphi) + i\sin(n\varphi)\big)",
        "beispiel": r"\big(\cos 30^\circ + i\sin 30^\circ\big)^3 = \cos 90^\circ + i\sin 90^\circ = i$.",
    },
    "Potenzieren in Exponentialform": {
        "text": r"In Exponentialform wird der Betrag $r$ mit $n$ potenziert und der Winkel $\varphi$ mit $n$ malgenommen.",
        "formel": r"\big(r \cdot e^{i\varphi}\big)^n = r^n \cdot e^{in\varphi}",
        "beispiel": r"\big(2e^{i\frac{\pi}{4}}\big)^2 = 2^2 \cdot e^{i\frac{\pi}{2}} = 4i$.",
    },
    "n-te Einheitswurzeln": {
        "text": r"Die $n$ Lösungen der Gleichung $z^n = 1$. Sie liegen gleichmäßig verteilt auf dem Einheitskreis und bilden ein regelmäßiges $n$-Eck.",
        "formel": r"z_k = e^{i\frac{2\pi k}{n}} \quad \text{für } k = 0, 1, \dots, n-1",
        "beispiel": r"Die $4$. Einheitswurzeln ($n=4$) sind $1$, $i$, $-1$ und $-i$.",
    },
    "n-te Wurzeln einer komplexen Zahl": {
        "text": r"Zu einer Zahl $w = \rho e^{i\alpha} \neq 0$ besitzt die Gleichung $z^n = w$ genau $n$ verschiedene Lösungen in $\mathbb{C}$.",
        "formel": r"z_k = \sqrt[n]{\rho} \cdot e^{i\frac{\alpha + 2\pi k}{n}} \quad \text{für } k = 0, 1, \dots, n-1",
        "beispiel": r"Die Quadratwurzeln aus $-4$ ($4e^{i\pi}$) sind $2e^{i\frac{\pi}{2}} = 2i$ und $2e^{i\frac{3\pi}{2}} = -2i$.",
    },
    "Fundamentalsatz der Algebra": {
        "text": r"Jedes Polynom vom Grad $n \ge 1$ mit komplexen (oder reellen) Koeffizienten besitzt in $\mathbb{C}$ genau $n$ Nullstellen, gezählt mit Vielfachheiten.",
        "formel": r"a_n z^n + a_{n-1} z^{n-1} + \dots + a_1 z + a_0 = 0 \quad (a_n \neq 0)",
        "beispiel": r"Das Polynom $z^2 + 1$ vom Grad $2$ hat in $\mathbb{C}$ die zwei Nullstellen $i$ und $-i$.",
    },
    "Quadratische Gleichungen in C": {
        "text": r"Auch wenn der Ausdruck unter der Wurzel (die Diskriminante) negativ ist, lassen sich quadratische Gleichungen in $\mathbb{C}$ vollständig lösen.",
        "formel": r"z^2 + pz + q = 0 \implies z_{1,2} = -\frac{p}{2} \pm \sqrt{\left(\frac{p}{2}\right)^2 - q}",
        "beispiel": r"Für $z^2 + 2z + 5 = 0$ gilt $z_{1,2} = -1 \pm \sqrt{1 - 5} = -1 \pm 2i$.",
    },
    "Kosinus und Sinus durch e^(iz)": {
        "text": r"Aus der Eulerschen Formel lassen sich Kosinus und Sinus direkt über komplexe Exponentialfunktionen ausdrücken.",
        "formel": r"\cos\varphi = \frac{e^{i\varphi} + e^{-i\varphi}}{2}, \quad \sin\varphi = \frac{e^{i\varphi} - e^{-i\varphi}}{2i}",
        "beispiel": r"Für $\varphi = 0$ folgt $\cos 0 = \frac{1 + 1}{2} = 1$ und $\sin 0 = \frac{1 - 1}{2i} = 0$.",
    },
    "Konjugationsregeln": {
        "text": r"Die komplexe Konjugation lässt sich bei Summen, Differenzen, Produkten und Quotienten auf die einzelnen Zahlen aufteilen.",
        "formel": r"\overline{z_1 + z_2} = \bar{z}_1 + \bar{z}_2, \quad \overline{z_1 \cdot z_2} = \bar{z}_1 \cdot \bar{z}_2",
        "beispiel": r"$\overline{(1 + i)(2 + i)} = \overline{(1 + 3i)} = 1 - 3i = (1 - i)(2 - i)$.",
    },
    "Abstand zweier Punkte in C": {
        "text": r"Der geometrische Abstand zwischen zwei Punkten $z_1$ und $z_2$ in der Gaußschen Zahlenebene entspricht dem Betrag ihrer Differenz.",
        "formel": r"d(z_1, z_2) = |z_1 - z_2|",
        "beispiel": r"Der Abstand zwischen $z_1 = 1 + i$ und $z_2 = 4 + 5i$ ist $|(4 - 1) + (5 - 1)i| = |3 + 4i| = 5$.",
    },
    "Drehung in der Ebene": {
        "text": r"Multipliziert man eine komplexe Zahl mit $e^{i\alpha}$, wird ihr Ortsvektor um den Winkel $\alpha$ gegen den Uhrzeigersinn um den Ursprung gedreht.",
        "formel": r"z_{\text{gedreht}} = z \cdot e^{i\alpha}",
        "beispiel": r"Dreht man $z = 1$ um $\alpha = \frac{\pi}{2}$ ($90^\circ$), erhält man $1 \cdot e^{i\frac{\pi}{2}} = i$.",
    },
    "Streckung in der Ebene": {
        "text": r"Die Multiplikation mit einer positiven reellen Zahl $k > 0$ streckt oder staucht den Abstand zum Ursprung um den Faktor $k$, ohne den Winkel zu verändern.",
        "formel": r"z_{\text{gestreckt}} = k \cdot z \quad (k > 0)",
        "beispiel": r"Mit $k = 3$ wird $z = 1 + i$ zu $3 + 3i$ (Abstand verdreifacht, Winkel bleibt gleich).",
    },
    "Spiegelung an der reellen Achse": {
        "text": r"Die Abbildung $z \mapsto \bar{z}$ spiegelt jeden Punkt der Gaußschen Zahlenebene an der reellen Achse.",
        "formel": r"z = a + bi \mapsto \bar{z} = a - bi",
        "beispiel": r"Der Punkt $(2 \mid 3)$ wird an der reellen Achse auf $(2 \mid -3)$ gespiegelt.",
    },
    "Kreisgleichung in C": {
        "text": r"Alle komplexen Zahlen $z$, die von einem Mittelpunkt $z_0$ denselben Abstand $R > 0$ haben, bilden einen Kreis in der Gaußschen Ebene.",
        "formel": r"|z - z_0| = R \quad (R > 0)",
        "beispiel": r"$|z - (1 + 2i)| = 3$ beschreibt einen Kreis um $1 + 2i$ mit Radius $3$.",
    },
    "Wechselstromtechnik": {
        "text": r"In der Elektrotechnik helfen komplexe Zahlen (Zeiger und komplexe Widerstände), Rechnungen mit sinusförmigen Wechselgrößen übersichtlich zu halten.",
        "formel": r"\underline{Z} = R + jX",
        "beispiel": r"Statt mit Phasenverschiebungen per Winkelsatz zu rechnen, nutzt man komplexe Zeigerdarstellungen.",
    },
    "Signalverarbeitung und Fourier-Analyse": {
        "text": r"Komplexe Schwingungen $e^{i\omega t}$ dienen dazu, Signale in Frequenzanteile zu zerlegen und Systeme oder Filter mathematisch zu beschreiben.",
        "formel": r"e^{i\omega t} = \cos(\omega t) + i\sin(\omega t)",
        "beispiel": r"Ein Audiosignal lässt sich als Überlagerung verschiedener Frequenzanteile untersuchen.",
    },
    "Fraktale": {
        "text": r"Durch wiederholtes Anwenden einfacher komplexer Rechenvorschriften entstehen in der komplexen Ebene oft fein verzweigte, selbstähnliche Muster.",
        "formel": r"z_{n+1} = z_n^2 + c \quad (z_0 = 0,\; c \in \mathbb{C})",
        "beispiel": r"Bei der Mandelbrot-Menge prüft man für verschiedene $c \in \mathbb{C}$, ob die Folge beschränkt bleibt.",
    },
}

    if st.session_state.aktiver_begriff is not None:
        begriff = st.session_state.aktiver_begriff
        eintrag = wiki_begriffe[begriff]

        if st.button("← Zurück zur alphabetischen Begriffsliste"):
            st.session_state.aktiver_begriff = None
            st.rerun()

        st.subheader(begriff)
        st.markdown(eintrag["text"])
        st.latex(eintrag["formel"])
        st.markdown("**Beispiel:** " + eintrag["beispiel"])

    else:                                                                               # Begriffe nach alphabet sortieren
        sortierte_begriffe = sorted(wiki_begriffe.keys(), key=str.lower)
        
        eingabe = st.text_input(
            "Begriff suchen",
            value=st.session_state.wiki_suche,
            placeholder="z. B. Imaginärteil oder Realteil...",
        )
        if eingabe.strip() != st.session_state.wiki_suche:
            st.session_state.wiki_suche = eingabe.strip()
            st.rerun()

        aktuelle_suche = st.session_state.wiki_suche

        if len(aktuelle_suche) < 2:
            st.info("Bitte gib mindestens 2 Zeichen ein, um gezielt zu filtern.")
            angezeigte_begriffe = sortierte_begriffe
        else:
            suche_klein = aktuelle_suche.lower()
            treffer = [
                b for b in sortierte_begriffe
                if suche_klein in b.lower()
                or suche_klein in wiki_begriffe[b]["text"].lower()
                or suche_klein in wiki_begriffe[b]["formel"].lower()
            ]
            angezeigte_begriffe = treffer

        if aktuelle_suche:
            suche_klein = aktuelle_suche.lower()
    
            def bewertung(begriff):
                titel = begriff.lower()

                if titel.startswith(suche_klein):
                    return (0, titel.find(suche_klein), titel)
                if suche_klein in titel:
                    return (1, titel.find(suche_klein), titel)
                return None

            treffer = [b for b in sortierte_begriffe if bewertung(b) is not None]
            treffer.sort(key=bewertung)

            col_info, col_reset = st.columns([4, 2])
            with col_info:
                st.write(f"Suchergebnisse für **{aktuelle_suche}** ({len(treffer)} Treffer):")
            with col_reset:
                if st.button("Filter löschen"):
                    st.session_state.wiki_suche = ""
                    st.rerun()

            angezeigte_begriffe = treffer
        else:
            st.write("Klicke rechts auf **Anschauen**, um die Seite des Begriffs zu öffnen:")
            angezeigte_begriffe = sortierte_begriffe

        if not angezeigte_begriffe:
            st.info("Kein passender Begriff gefunden. Versuche ein anderes Wort oder lösche den Filter.")

        for i, begriff in enumerate(angezeigte_begriffe, start=1):
            col_nr, col_begriff, col_btn = st.columns([1, 4, 2])
            with col_nr:
                st.write(i)
            with col_begriff:
                st.write(begriff)
            with col_btn:
                if st.button("Anschauen", key=f"wiki_btn_{begriff}"):
                    st.session_state.aktiver_begriff = begriff
                    st.rerun()

        
elif st.session_state.seite == "Anleitung":                                               # Anleitung
    st.title("Anleitung")
    st.write("Dieses Tool ist dafür ausgelegt, um dem Nutzer einen Überblick rund um die komplexen Zahlen zu verschaffen. Dabei wird das Tool in 3 wichtige Teile unterschieden. Es gibt einen Rechner, der mit komplexen Zahlen arbeiten kann, ein Graphikmenü innerhalb der Gausschen Zahlen Ebene mit Punkten für ein besseres Verständnis, sowie ein Mathe-Wiki, damit man sich auch weites gehend alle nötigen Fragen die man hat genau dort selber beantworeten kann.")
    st.subheader("Navigation")
    st.write("Auf der Startseite **Home** wählst du einen der drei Bereiche aus: Rechner, Grafik Menü oder Mathe Wiki. Wenn du in einem Unterbereich bist, bringt dich der Button **← Zurück zum Home-Menü** oben wieder zurück zur Startseite.")
    st.subheader("Rechner")
    st.write("")
    st.subheader("Graphikmenü")
    st.write("Hier lassen sich komplexe Zahlen anschaulich als Punkte oder Pfeile (Vektoren) in der Gaußschen Zahlenebene betrachten. Die waagerechte Achse steht für den **Realteil**, die senkrechte Achse für den **Imaginärteil**.")
    st.subheader("Mathe-Wiki")
    st.write("Alle Begriffe sind **alphabetisch von A bis Z** sortiert und durchnummeriert. Klicke bei einem gewünschten Begriff rechts auf **Anschauen**, um die Detailseite zu öffnen. Dort findest du eine Erklärung, die passende Formel und ein Rechenbeispiel zum Nachvollziehen. Über **← Zurück zur alphabetischen Begriffsliste** kommst du wieder zur Gesamtübersicht aller Begriffe. Ganz oben findtest du außerdem eine Suchleiste. Um etwas zu suchen musst du mindestens 2 Buchstaben eingeben, anschließend werden dir alle Begriffe angezeigt, die deine eingegebene Buchstaben enthalten. Wenn du nach etwas neuem suchen möchtest, kannst du einfach auf **Filter löschen** klicken.")
    st.write("Das soll alles gewesen sein! Viel Spaß beim Nutzen :)")