from flask import Flask, jsonify
import random
import os

app = Flask(__name__)

# Наша база данных цитат
quotes = [
    {
        "id": 1,
        "quote": "Программирование — это искусство создавать решения для проблем, которых ещё нет.",
        "author": "Неизвестный программист"
    },
    {
        "id": 2,
        "quote": "Чтобы написать чистый код, сначала нужно написать грязный код, а потом его очистить.",
        "author": "Мартин Фаулер"
    },
    {
        "id": 3,
        "quote": "Лучше всего отлаживать код с помощью утёнка. Объясняйте ему каждую строчку.",
        "author": "Метод утёнка"
    },
    {
        "id": 4,
        "quote": "Есть только два вида языков программирования: те, на которые все всё время ругаются, и те, которые никто не использует.",
        "author": "Бьёрн Страуструп"
    },
    {
        "id": 5,
        "quote": "Иногда лучше сделать и пожалеть, чем не сделать и пожалеть вдвойне. Особенно если речь идёт о коммите кода.",
        "author": "Народная мудрость"
    }
]

@app.route('/')
def home():
    """Главная страница с информацией о API"""
    return jsonify({
        "message": "Добро пожаловать в сервис случайных цитат!",
        "endpoints": {
            "random_quote": "/quote",
            "health_check": "/health",
            "all_quotes": "/quotes"
        }
    })

@app.route('/health')
def health():
    """Эндпоинт для проверки здоровья сервиса (Kubernetes использует это)"""
    return jsonify({
        "status": "healthy",
        "service": "random-quote-service",
        "version": "1.0.0"
    }), 200

@app.route('/quote')
def get_random_quote():
    """Получить случайную цитату"""
    random_quote = random.choice(quotes)
    return jsonify(random_quote)

@app.route('/quotes')
def get_all_quotes():
    """Получить все цитаты"""
    return jsonify({
        "count": len(quotes),
        "quotes": quotes
    })

if __name__ == '__main__':
    # Важно: host='0.0.0.0' позволяет контейнеру принимать соединения извне
    port = int(os.environ.get('PORT', 5000))
    app.run(debug=True, host='0.0.0.0', port=port)