
import streamlit as st
import math
import matplotlib.pyplot as plt

# =====================================================
# 1. CONFIGURACION PRINCIPAL
# =====================================================

st.set_page_config(
    page_title="Calculadora de Triangulos",
    page_icon="📐",
    layout="centered"
)

AZUL = "#17365D"
ROJO = "#C0392B"
CELESTE = "#DCEAF7"

st.title("📐 CALCULADORA DE TRIÁNGULOS")
st.subheader("Ley de Senos y Ley de Cosenos")
st.caption(
    "Herramienta de cálculo para Ingeniería Civil y Topografía"
)


# =====================================================
# 2. FUNCIONES MATEMATICAS
# =====================================================

def validar_triangulo(a, b, c):

    return (
        a > 0 and b > 0 and c > 0
        and a + b > c
        and a + c > b
        and b + c > a
    )


def calcular_angulos(a, b, c):

    A = math.degrees(math.acos(
        max(-1, min(1, (b*b + c*c - a*a) / (2*b*c)))
    ))

    B = math.degrees(math.acos(
        max(-1, min(1, (a*a + c*c - b*b) / (2*a*c)))
    ))

    C = 180 - A - B

    return A, B, C


def calcular_area(a, b, c):

    s = (a + b + c) / 2

    return math.sqrt(max(
        0,
        s * (s-a) * (s-b) * (s-c)
    ))


# =====================================================
# 3. REPRESENTACION GRAFICA DEL TRIANGULO
# =====================================================

def dibujar_triangulo(a, b, c):

    # AB = c, AC = b, BC = a

    x = (b*b + c*c - a*a) / (2*c)
    y2 = b*b - x*x

    if y2 < -1e-9:
        return

    y = math.sqrt(max(0, y2))

    A = (0, 0)
    B = (c, 0)
    C = (x, y)

    fig, ax = plt.subplots(figsize=(8, 5.5))

    escala = max(a, b, c)

    # Relleno del triangulo

    ax.fill(
        [A[0], B[0], C[0]],
        [A[1], B[1], C[1]],
        color=CELESTE,
        alpha=0.9
    )

    # Contorno del triangulo

    ax.plot(
        [A[0], B[0], C[0], A[0]],
        [A[1], B[1], C[1], A[1]],
        color=AZUL,
        linewidth=2.5
    )

    # Calcular angulos

    ang_A, ang_B, ang_C = calcular_angulos(a, b, c)

    centro_x = (A[0] + B[0] + C[0]) / 3
    centro_y = (A[1] + B[1] + C[1]) / 3

    vertices = [
        (A, B, C, "A", ang_A),
        (B, A, C, "B", ang_B),
        (C, A, B, "C", ang_C)
    ]

    # -------------------------------------------------
    # VERTICES Y ANGULOS
    # -------------------------------------------------

    for punto, otro1, otro2, nombre, angulo in vertices:

        px, py = punto

        v1 = (
            otro1[0] - px,
            otro1[1] - py
        )

        v2 = (
            otro2[0] - px,
            otro2[1] - py
        )

        d1 = math.hypot(v1[0], v1[1])
        d2 = math.hypot(v2[0], v2[1])

        u1 = (v1[0]/d1, v1[1]/d1)
        u2 = (v2[0]/d2, v2[1]/d2)

        # Direccion de la bisectriz interior

        bx = u1[0] + u2[0]
        by = u1[1] + u2[1]

        db = math.hypot(bx, by)

        bx /= db
        by /= db

        # Punto del vertice

        ax.scatter(
            px, py,
            color=AZUL,
            s=45,
            zorder=5
        )

        # Nombre del vertice fuera del triangulo

        ax.text(
            px - bx * escala * 0.11,
            py - by * escala * 0.11,
            nombre,
            fontsize=13,
            fontweight="bold",
            color=AZUL,
            ha="center",
            va="center"
        )

        # Angulo dentro del triangulo

        distancia_angulo = min(d1, d2) * 0.27

        ax.text(
            px + bx * distancia_angulo,
            py + by * distancia_angulo,
            f"{angulo:.2f}°",
            fontsize=10,
            fontweight="bold",
            color=ROJO,
            ha="center",
            va="center",
            bbox=dict(
                facecolor="white",
                edgecolor="none",
                alpha=0.9,
                pad=2
            )
        )

    # -------------------------------------------------
    # ETIQUETAS DE LOS LADOS
    # -------------------------------------------------

    lados = [
        (A, C, f"b = {b:.2f} m"),
        (B, C, f"a = {a:.2f} m"),
        (A, B, f"c = {c:.2f} m")
    ]

    for p1, p2, etiqueta in lados:

        mx = (p1[0] + p2[0]) / 2
        my = (p1[1] + p2[1]) / 2

        dx = p2[0] - p1[0]
        dy = p2[1] - p1[1]

        longitud = math.hypot(dx, dy)

        nx = -dy / longitud
        ny = dx / longitud

        # Orientar etiqueta hacia afuera

        if (
            (mx + nx - centro_x)**2 + (my + ny - centro_y)**2
            <
            (mx - nx - centro_x)**2 + (my - ny - centro_y)**2
        ):
            nx = -nx
            ny = -ny

        ax.text(
            mx + nx * escala * 0.07,
            my + ny * escala * 0.07,
            etiqueta,
            fontsize=10,
            fontweight="bold",
            color=AZUL,
            ha="center",
            va="center",
            bbox=dict(
                facecolor="white",
                edgecolor="#B8C9D9",
                alpha=0.95,
                boxstyle="round,pad=0.3"
            )
        )

    # -------------------------------------------------
    # PRESENTACION DEL GRAFICO
    # -------------------------------------------------

    margen = escala * 0.25

    ax.set_xlim(
        min(A[0], B[0], C[0]) - margen,
        max(A[0], B[0], C[0]) + margen
    )

    ax.set_ylim(
        min(A[1], B[1], C[1]) - margen,
        max(A[1], B[1], C[1]) + margen
    )

    ax.set_aspect("equal", adjustable="box")
    ax.axis("off")

    fig.tight_layout(pad=1.5)

    st.pyplot(fig, use_container_width=True)

    plt.close(fig)


# =====================================================
# 4. MOSTRAR RESULTADOS
# =====================================================

def mostrar_resultados(a, b, c, titulo):

    A, B, C = calcular_angulos(a, b, c)

    area = calcular_area(a, b, c)
    perimetro = a + b + c

    st.success(titulo)

    # Lados y angulos

    col1, col2 = st.columns(2)

    with col1:

        st.markdown("#### Lados")

        st.metric("Lado a", f"{a:.4f} m")
        st.metric("Lado b", f"{b:.4f} m")
        st.metric("Lado c", f"{c:.4f} m")

    with col2:

        st.markdown("#### Ángulos")

        st.metric("Ángulo A", f"{A:.4f}°")
        st.metric("Ángulo B", f"{B:.4f}°")
        st.metric("Ángulo C", f"{C:.4f}°")

    st.divider()

    col3, col4 = st.columns(2)

    with col3:

        st.metric("Área", f"{area:.4f} m²")

    with col4:

        st.metric("Perímetro", f"{perimetro:.4f} m")

    st.write("### Representación gráfica")

    dibujar_triangulo(a, b, c)

    st.info(
        f"Suma de ángulos: {A+B+C:.4f}°"
    )


# =====================================================
# 5. PESTAÑAS PRINCIPALES
# =====================================================

tab1, tab2 = st.tabs([
    "LEY DE SENOS",
    "LEY DE COSENOS"
])


# =====================================================
# 6. LEY DE SENOS
# =====================================================

with tab1:

    st.write("### Selecciona el tipo de cálculo")

    caso_senos = st.radio(
        "Método de resolución:",
        [
            "Dos lados y un ángulo",
            "Un lado y dos ángulos"
        ],
        horizontal=True,
        key="radio_senos"
    )

    # -------------------------------------------------
    # CASO 1: DOS LADOS Y UN ANGULO
    # -------------------------------------------------

    if caso_senos == "Dos lados y un ángulo":

        st.write("### Datos conocidos")

        a = st.number_input(
            "Lado a (m)",
            min_value=0.0001,
            value=10.0,
            key="s_a"
        )

        A = st.number_input(
            "Ángulo A (grados)",
            min_value=0.0001,
            max_value=179.9999,
            value=30.0,
            key="s_A"
        )

        b = st.number_input(
            "Lado b (m)",
            min_value=0.0001,
            value=8.0,
            key="s_b"
        )

        if st.button(
            "CALCULAR LEY DE SENOS",
            key="btn_senos1",
            use_container_width=True
        ):

            seno_B = (
                b * math.sin(math.radians(A)) / a
            )

            if seno_B > 1 + 1e-10:

                st.error(
                    "No existe un triángulo con estos datos."
                )

            else:

                seno_B = max(-1, min(1, seno_B))

                B1 = math.degrees(
                    math.asin(seno_B)
                )

                posibles = [B1, 180 - B1]

                soluciones = []

                for B in posibles:

                    C = 180 - A - B

                    if B <= 0 or C <= 0:
                        continue

                    c = (
                        a * math.sin(math.radians(C))
                        / math.sin(math.radians(A))
                    )

                    if validar_triangulo(a, b, c):

                        if not any(
                            abs(B - sol[0]) < 0.000001
                            for sol in soluciones
                        ):

                            soluciones.append((B, C, c))

                if not soluciones:

                    st.error(
                        "No se puede formar un triángulo."
                    )

                else:

                    for i, (B, C, c) in enumerate(soluciones, 1):

                        st.subheader(f"Solución {i}")

                        mostrar_resultados(
                            a, b, c,
                            f"Resultado de la solución {i}"
                        )

    # -------------------------------------------------
    # CASO 2: UN LADO Y DOS ANGULOS
    # -------------------------------------------------

    else:

        st.write("### Datos conocidos")

        a = st.number_input(
            "Lado a (m)",
            min_value=0.0001,
            value=10.0,
            key="s2_a"
        )

        A = st.number_input(
            "Ángulo A (grados)",
            min_value=0.0001,
            max_value=179.9999,
            value=50.0,
            key="s2_A"
        )

        B = st.number_input(
            "Ángulo B (grados)",
            min_value=0.0001,
            max_value=179.9999,
            value=60.0,
            key="s2_B"
        )

        if st.button(
            "CALCULAR LEY DE SENOS",
            key="btn_senos2",
            use_container_width=True
        ):

            C = 180 - A - B

            if C <= 0:

                st.error(
                    "La suma de A y B debe ser menor de 180°."
                )

            else:

                b = (
                    a * math.sin(math.radians(B))
                    / math.sin(math.radians(A))
                )

                c = (
                    a * math.sin(math.radians(C))
                    / math.sin(math.radians(A))
                )

                if validar_triangulo(a, b, c):

                    mostrar_resultados(
                        a, b, c,
                        "Resultado - Ley de Senos "
                        "(un lado y dos ángulos)"
                    )

                else:

                    st.error(
                        "Los datos no forman un triángulo válido."
                    )


# =====================================================
# 7. LEY DE COSENOS
# =====================================================

with tab2:

    st.write("### Selecciona el tipo de cálculo")

    caso_cosenos = st.radio(
        "Método de resolución:",
        [
            "Dos lados y un ángulo",
            "Tres lados"
        ],
        horizontal=True,
        key="radio_cosenos"
    )

    # -------------------------------------------------
    # CASO 1: DOS LADOS Y UN ANGULO
    # -------------------------------------------------

    if caso_cosenos == "Dos lados y un ángulo":

        st.write("### Datos conocidos")

        a = st.number_input(
            "Lado a (m)",
            min_value=0.0001,
            value=5.0,
            key="c2_a"
        )

        b = st.number_input(
            "Lado b (m)",
            min_value=0.0001,
            value=7.0,
            key="c2_b"
        )

        C = st.number_input(
            "Ángulo C (grados)",
            min_value=0.0001,
            max_value=179.9999,
            value=60.0,
            key="c2_C"
        )

        if st.button(
            "CALCULAR LEY DE COSENOS",
            key="btn_cosenos1",
            use_container_width=True
        ):

            c2 = (
                a*a + b*b
                - 2*a*b*math.cos(math.radians(C))
            )

            if c2 <= 0:

                st.error(
                    "No se puede formar el triángulo."
                )

            else:

                c = math.sqrt(c2)

                if validar_triangulo(a, b, c):

                    mostrar_resultados(
                        a, b, c,
                        "Resultado - Ley de Cosenos "
                        "(dos lados y un ángulo)"
                    )

                else:

                    st.error(
                        "Los datos no forman un triángulo válido."
                    )

    # -------------------------------------------------
    # CASO 2: TRES LADOS
    # -------------------------------------------------

    else:

        st.write("### Datos conocidos")

        a = st.number_input(
            "Lado a (m)",
            min_value=0.0001,
            value=5.0,
            key="c3_a"
        )

        b = st.number_input(
            "Lado b (m)",
            min_value=0.0001,
            value=6.0,
            key="c3_b"
        )

        c = st.number_input(
            "Lado c (m)",
            min_value=0.0001,
            value=7.0,
            key="c3_c"
        )

        if st.button(
            "CALCULAR LEY DE COSENOS",
            key="btn_cosenos2",
            use_container_width=True
        ):

            if validar_triangulo(a, b, c):

                mostrar_resultados(
                    a, b, c,
                    "Resultado - Ley de Cosenos "
                    "(tres lados)"
                )

            else:

                st.error(
                    "Los lados no forman un triángulo válido."
                )


# =====================================================
# 8. PIE DE PAGINA
# =====================================================

st.divider()

st.caption(
    "Calculadora de Ingeniería Civil y Topografía | "
    "Desarrollada con Python"
)
