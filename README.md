# demo_chatbot_reto2

Proyecto Python de chatbot con IA ubicado en `chatbot-ia/`.

## Requisitos

- Python 3.13
- [uv](https://docs.astral.sh/uv/)
- Una clave de API de OpenAI

## Configuracion

Antes de iniciar el proyecto, crea el archivo `.env` dentro de `chatbot-ia/`:

```bash
cd chatbot-ia
cp .env.example .env
```

Luego abre `chatbot-ia/.env` y reemplaza el valor de ejemplo por tu clave real:

```dotenv
OPENAI_API_KEY=tu_clave_real
```

No subas el archivo `.env` al repositorio ni compartas su contenido. El archivo ya esta excluido por `.gitignore`.

## Instalacion e inicio

Desde la raiz del repositorio:

```bash
cd chatbot-ia
uv sync
uv run chatbot-ia
```