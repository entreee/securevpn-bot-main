# securevpn-bot-main

Основной Telegram бот для SecureVPN.

## Структура

- `app/bot/` - Обработчики Telegram (handlers, callbacks, keyboards)
- `app/services/` - Сервисы бота (API клиент, форматирование сообщений)
- `app/data/` - Статические данные (тексты, тарифы)

## Зависимости

- `securevpn-shared` - Общий пакет
- `aiogram` - Telegram Bot API
- `httpx` - HTTP клиент для API backend

## Запуск

```bash
python app/main.py
```

## Переменные окружения

- `TELEGRAM_API_KEY` - Токен Telegram бота
- `API_BACKEND_URL` - URL API backend (по умолчанию: http://api-backend:8000)

