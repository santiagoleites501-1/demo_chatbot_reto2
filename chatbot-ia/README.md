# Chatbot IA

## Requisitos

- Python 3.13
- [uv](https://docs.astral.sh/uv/)
- Una clave de API de OpenAI

## Configuracion

Desde esta carpeta, crea el archivo `.env` a partir del ejemplo:

```bash
cp .env.example .env
```

Abre `.env` y reemplaza el valor de ejemplo:

```dotenv
OPENAI_API_KEY=tu_clave_real
```

No subas el archivo `.env` al repositorio ni compartas su contenido.

## Instalacion e inicio

```bash
uv sync
uv run chatbot-ia
```