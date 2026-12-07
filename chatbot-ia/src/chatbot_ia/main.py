import os

from openai import OpenAI, OpenAIError
from dotenv import load_dotenv


def main() -> None:
    load_dotenv()
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key or api_key == "tu_clave":
        print("Error: falta una clave de API válida.")
        print("Configura OPENAI_API_KEY en el archivo .env:")
        print('OPENAI_API_KEY="tu_clave"')
        return

    try:
        client = OpenAI(api_key=api_key)
    except OpenAIError as error:
        print(f"Error al iniciar el cliente de OpenAI: {error}")
        return

    print("=" * 35)
    print("       CHATBOT CON IA")
    print("=" * 35)
    print("Escribi 'salir' para terminar.\n")

    while True:
        mensaje = input("Vos: ")

        if mensaje.lower() == "salir":
            print("Bot: ¡Hasta luego!")
            break

        try:
            respuesta = client.responses.create(
                model="gpt-4.1-mini",
                input=mensaje,
            )

            print("\nBot:", respuesta.output_text, "\n")

        except Exception as error:
            print("Error al conectar con la API:", error)


if __name__ == "__main__":
    main()
