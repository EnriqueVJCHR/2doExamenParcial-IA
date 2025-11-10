# main.py
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
import os

# === CONFIGURACIÓN DEL MODELO ===
def crear_modelo_simple():
    """
    Crea un chain que actúa como asistente general (sin memoria).
    Puede responder sobre cualquier tema.
    """
    # Cargar variables del archivo .env
    load_dotenv()
    api_key = os.getenv("GOOGLE_API_KEY")

    if not api_key:
        raise ValueError("La variable GOOGLE_API_KEY no está definida en el archivo .env")

    # Crear el modelo base
    llm = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash",
        temperature=0.7,
        google_api_key=api_key
    )

    # Crear la plantilla del prompt
    prompt = ChatPromptTemplate.from_messages([
        (
            "system",
            "Eres un asistente útil, claro y conversacional. "
            "Puedes responder sobre cualquier tema, explicar conceptos, "
            "ayudar con programación, ciencia, cultura o tareas generales. "
            "Usa un tono amable y profesional."
        ),
        ("human", "{input}")
    ])

    # Definir cómo se interpretará la salida
    output_parser = StrOutputParser()

    # Crear el chain completo
    chain = prompt | llm | output_parser
    return chain


# === FUNCIÓN PARA USAR EN LA INTERFAZ ===
def obtener_respuesta(texto_usuario: str, chain=None):
    """
    Recibe un texto del usuario y devuelve la respuesta del modelo.
    Ideal para conectar con una interfaz gráfica.
    """
    try:
        if chain is None:
            # Si no se pasa un modelo, crear uno nuevo
            chain = crear_modelo_simple()

        # Ejecutar el modelo con el input
        respuesta = chain.invoke({"input": texto_usuario})
        return respuesta.strip()
    except Exception as e:
        return f"⚠️ Error al generar respuesta: {str(e)}"


# --- PRUEBA OPCIONAL DESDE CONSOLA ---
if __name__ == "__main__":
    print("Probando el modelo 'Asistente general'...\n")
    modelo = crear_modelo_simple()
    while True:
        user_input = input("Tú: ")
        if user_input.lower() in ["salir", "exit"]:
            break
        print("Asistente:", obtener_respuesta(user_input, modelo))
