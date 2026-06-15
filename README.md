# l3tr4chk

Bot de Telegram para análisis de texto.

## Funciones

- `/start` — Bienvenida
- `/help` — Ayuda
- `/stats <texto>` — Análisis de texto
- Enviar cualquier mensaje → análisis automático (caracteres, letras, palabras, frecuencia)

## Setup

```bash
pip install -r requirements.txt
cp .env.example .env
# edita .env y pon tu BOT_TOKEN
python bot.py
```

## Obtener token

1. Habla con [@BotFather](https://t.me/BotFather) en Telegram
2. Usa `/newbot` y sigue los pasos
3. Copia el token al archivo `.env`
