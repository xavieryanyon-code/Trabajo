import streamlit as st

st.title ("🧮 Resolución de ecuaciones de primer grado")

# ===========================================
# Programa para resolver ecuaciones de primer grado
# Autor: [Tu nombre o usuario de GitHub]
# Descripción: Resuelve ecuaciones del tipo ax + b = 0
# ===========================================

def resolver_ecuacion(a: float, b: float) -> str:
    """
    Resuelve una ecuación de primer grado de la forma: ax + b = 0
    Parámetros:
        a (float): Coeficiente de x
        b (float): Término independiente
    Retorna:
        str: Solución o mensaje correspondiente
    """
    if a == 0:
        if b == 0:
            return "La ecuación tiene infinitas soluciones."
        else:
            return "La ecuación no tiene solución."
    else:
        x = -b / a
        return f"La solución es: x = {x:.2f}"


def main():
    print("=== Resolver ecuaciones de primer grado ===")
    try:
        a = float(input("Introduce el valor de a: "))
        b = float(input("Introduce el valor de b: "))
        resultado = resolver_ecuacion(a, b)
        print(resultado)
    except ValueError:
        print("Por favor, introduce valores numéricos válidos.")


if __name__ == "__main__":
    main()
