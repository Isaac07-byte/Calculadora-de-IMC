"""
Módulo: calculadora_imc.py
Propósito: Calcular el Índice de Masa Corporal y categorizar el resultado.
"""

# Definición de Constantes de Clasificación (PEP 8)
LIMITE_BAJO_PESO = 18.5
LIMITE_NORMAL = 25.0
LIMITE_SOBREPESO = 30.0


def calcular_imc(peso_kg, altura_m):
    """
    Calcula el IMC y retorna la categoría correspondiente.

    Args:
        peso_kg (float): Peso de la persona en kilogramos.
        altura_m (float): Altura de la persona en metros.

    Returns:
        dict: Contiene el valor del IMC y su clasificación diagnóstica.
    """
    if altura_m <= 0:
        return {"error": "La altura debe ser mayor a cero."}

    valor_imc = peso_kg / (altura_m**2)
    valor_imc = round(valor_imc, 1)

    # Clasificación de resultados utilizando constantes
    if valor_imc < LIMITE_BAJO_PESO:
        categoria = "Bajo peso"
    elif LIMITE_BAJO_PESO <= valor_imc < LIMITE_NORMAL:
        categoria = "Peso normal"
    elif LIMITE_NORMAL <= valor_imc < LIMITE_SOBREPESO:
        categoria = "Sobrepeso"
    else:
        categoria = "Obesidad"

    return {"imc": valor_imc, "clasificacion": categoria}


def ejecutar_interfaz_imc():
    """
    Maneja la interacción con el usuario y la captura segura de datos.
    Implementa validación de excepciones para garantizar la robustez.
    """
    print("--- Sistema de Cálculo de IMC ---")

    try:
        # Capturamos los datos convirtiéndolos explícitamente a números decimales
        peso = float(input("Ingresa tu peso en kilogramos (ej. 70.5): "))
        altura = float(input("Ingresa tu altura en metros (ej. 1.75): "))

        # Invocamos la lógica central
        resultado = calcular_imc(peso, altura)

        # Verificamos si la función lógica devolvió una advertencia de regla de negocio
        if "error" in resultado:
            print(f"\nAdvertencia: {resultado['error']}")
        else:
            print(
                f"\nResultado IMC: {resultado['imc']} "
                f"- Clasificación: {resultado['clasificacion']}"
            )

    except ValueError:
        # Capturamos el error si el usuario ingresa texto o formatos inválidos
        print(
            "\nError de formato: Por favor, ingresa únicamente valores "
            "numéricos (utiliza un punto para los decimales)."
        )


# Bloque de Ejecución Principal
if __name__ == "__main__":
    ejecutar_interfaz_imc()
