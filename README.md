# Crew Mentor

Система агентов на базе CrewAI для анализа кода HTML, CSS, JavaScript и обучения программированию.

## 🎯 Возможности

### 🤖 Агенты

1. **Аналитик кода** (`CodeAnalystAgent`)
   - Анализ стиля кода HTML, CSS, JavaScript
   - Поиск нарушений ESLint правил
   - Выявление типовых ошибок
   - Рекомендации по улучшению

2. **Учебный наставник** (`MentorAgent`)
   - Формирование обучающих комментариев
   - Объяснение ошибок простым языком
   - Рекомендации по улучшению навыков
   - Создание индивидуальных планов обучения

3. **Генератор тестов** (`TestGeneratorAgent`)
   - Автоматическое создание юнит-тестов
   - Поддержка Jest, Mocha, Vitest
   - Интеграционные тесты
   - Документация для тестов

## 🚀 Установка и запуск

### 1. Активация виртуального окружения
```bash
source venv/bin/activate
```

### 2. Установка зависимостей
```bash
pip install -r requirements.txt
```

### 3. Настройка API ключа (OpenAI или ProxiAPI)
```bash
# Скопируйте config.env в .env
cp config.env .env

# Вариант A: OpenAI напрямую
OPENAI_API_KEY=your_actual_api_key_here

# Вариант B: ProxiAPI (OpenAI-совместимый прокси)
# Если задать эти переменные, приложение автоматически будет отправлять запросы через ProxiAPI
PROXIAPI_API_KEY=your_proxiapi_key_here
PROXIAPI_BASE_URL=https://api.proxiapi.com/v1
```

### 4. Запуск проекта
```bash
python main.py
```

## 📁 Структура проекта

```
crew-mentor/
├── venv/                    # Виртуальное окружение
├── main.py                  # Основной файл с демонстрацией
├── code_analyst.py          # Агент-аналитик кода
├── mentor_agent.py          # Агент-наставник
├── test_generator.py        # Агент-генератор тестов
├── examples.py              # Примеры использования
├── requirements.txt         # Зависимости проекта
├── config.env              # Пример конфигурации
└── README.md               # Документация
```

## 🔧 Использование

### Базовое использование

```python
from code_analyst import CodeAnalystAgent
from mentor_agent import MentorAgent
from test_generator import TestGeneratorAgent

# Создание агентов
analyst = CodeAnalystAgent()
mentor = MentorAgent()
test_gen = TestGeneratorAgent()

# Анализ кода
js_code = "function add(a, b) { return a + b; }"
analysis = analyst.analyze_code(js_code, "javascript")

# Наставничество
feedback = mentor.create_mentoring_feedback("Анализ показал проблемы...", "beginner")

# Генерация тестов
tests = test_gen.generate_unit_tests(js_code, "javascript", "jest")
```

### Работа в команде

```python
from crewai import Task, Crew

# Создание задач
analysis_task = Task(
    description="Проанализируйте код",
    agent=analyst.get_agent(),
    expected_output="Анализ кода"
)

mentoring_task = Task(
    description="Создайте обучающие комментарии",
    agent=mentor.get_agent(),
    expected_output="Обучающие материалы",
    context=[analysis_task]
)

# Создание команды
crew = Crew(
    agents=[analyst.get_agent(), mentor.get_agent()],
    tasks=[analysis_task, mentoring_task],
    verbose=True
)

# Запуск
result = crew.kickoff()
```

## 📚 Примеры

Запустите файл с примерами:
```bash
python examples.py
```

### Анализ HTML
```python
html_code = """
<div class="container">
    <h1>Welcome</h1>
    <img src="image.jpg" alt="">
</div>
"""
analysis = analyst.analyze_code(html_code, "html")
```

### Анализ CSS
```python
css_code = """
.container { width: 100%; }
h1 { color: blue; }
"""
analysis = analyst.analyze_code(css_code, "css")
```

### Анализ JavaScript
```python
js_code = """
function calculateTotal(items) {
    let total = 0;
    for(let i = 0; i < items.length; i++) {
        total += items[i].price;
    }
    return total;
}
"""
analysis = analyst.analyze_code(js_code, "javascript")
```

## ⚙️ Конфигурация

### Переменные окружения

```env
# Основной API ключ
OPENAI_API_KEY=your_openai_api_key_here

# Альтернативные провайдеры
ANTHROPIC_API_KEY=your_anthropic_api_key_here
GOOGLE_API_KEY=your_google_api_key_here

# Настройки модели
MODEL_NAME=gpt-4
TEMPERATURE=0.1
```

### Настройка агентов

```python
# Кастомная модель
analyst = CodeAnalystAgent(llm_model="gpt-3.5-turbo")
mentor = MentorAgent(llm_model="claude-3-sonnet")
test_gen = TestGeneratorAgent(llm_model="gpt-4")
```

## 🎓 Уровни обучения

Агент-наставник поддерживает разные уровни студентов:

- **beginner** - Максимально простые объяснения с аналогиями
- **intermediate** - Технические термины с объяснениями  
- **advanced** - Профессиональная терминология и паттерны

```python
# Для начинающих
feedback = mentor.create_mentoring_feedback(analysis, "beginner")

# Для продвинутых
feedback = mentor.create_mentoring_feedback(analysis, "advanced")
```

## 🧪 Фреймворки тестирования

Поддерживаемые фреймворки:

- **Jest** (по умолчанию)
- **Mocha** с Chai
- **Vitest**

```python
# Jest тесты
tests = test_gen.generate_unit_tests(code, "javascript", "jest")

# Mocha тесты
tests = test_gen.generate_unit_tests(code, "javascript", "mocha")

# Vitest тесты
tests = test_gen.generate_unit_tests(code, "javascript", "vitest")
```

## 🔍 Типы анализа

### Аналитик кода проверяет:

1. **Стиль кода**
   - Соответствие стандартам
   - Читаемость и структура
   - Именование переменных
   - Форматирование

2. **ESLint правила**
   - Синтаксические ошибки
   - Неиспользуемые переменные
   - Проблемы с областью видимости

3. **Типовые ошибки**
   - Потенциальные баги
   - Проблемы производительности
   - Нарушения безопасности

4. **Лучшие практики**
   - Современные стандарты
   - Доступность (a11y)
   - SEO оптимизация

## 🚨 Обработка ошибок

```python
try:
    result = crew.kickoff()
except Exception as e:
    print(f"Ошибка: {e}")
    # Проверьте API ключ и настройки
```

## 📈 Расширение функциональности

### Добавление нового агента

```python
from crewai import Agent

class CustomAgent:
    def __init__(self, llm_model="gpt-4"):
        self.agent = Agent(
            role="Custom Role",
            goal="Custom Goal",
            backstory="Custom backstory",
            llm=llm_model
        )
    
    def get_agent(self):
        return self.agent
```

### Кастомные задачи

```python
custom_task = Task(
    description="Ваша задача",
    agent=custom_agent.get_agent(),
    expected_output="Ожидаемый результат",
    context=[other_tasks]  # Зависимости
)
```

## 🤝 Вклад в проект

1. Форкните репозиторий
2. Создайте ветку для новой функции
3. Внесите изменения
4. Создайте Pull Request

## 📄 Лицензия

MIT License

## 🆘 Поддержка

При возникновении проблем:

1. Проверьте настройки API ключа
2. Убедитесь в активации виртуального окружения
3. Проверьте установку зависимостей
4. Создайте Issue в репозитории

---

**Crew Mentor** - ваш персональный помощник в изучении программирования! 🚀
