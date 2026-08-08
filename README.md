# 🛒 Wildberries Parser

Парсер товаров с сайта Wildberries (поиск по запросу: «куртка зимняя женская»).

Собирает данные:
- Бренд
- Цена
- Рейтинг

Сохраняет результат в Excel-файл `wildberries_products.xlsx`.

---

## 🚀 Быстрый старт

### 1. Клонируйте репозиторий
git clone https://github.com/your-username/wildberries-parser.git
cd wildberries-parser

### 2. Установите зависимости
pip install -r requirements.txt

### 3. Запустите парсер
python parser.py

### Структура проекта
```
wildberries-parser/
├── parser.py              # Основной скрипт
├── requirements.txt       # Зависимости
├── wildberries_products.xlsx  # Результат (создаётся автоматически)
└── README.md              # Этот файл
```
