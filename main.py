#!/usr/bin/env python3
"""
Основной файл проекта crew-mentor
Демонстрация работы агентов для анализа кода и обучения
"""

from crewai import Agent, Task, Crew
import os
from dotenv import load_dotenv
from code_analyst import CodeAnalystAgent
from mentor_agent import MentorAgent
from test_generator import TestGeneratorAgent

# Загружаем переменные окружения
load_dotenv()

# Настройка ProxiAPI как OpenAI-совместимого прокси (если установлены переменные PROXIAPI_*)
proxi_key = os.getenv('PROXIAPI_API_KEY')
proxi_base = os.getenv('PROXIAPI_BASE_URL')
if proxi_key and proxi_base:
    # Пробрасываем ключ и базовый URL в переменные, совместимые с OpenAI SDK/клиентами
    os.environ['OPENAI_API_KEY'] = proxi_key
    os.environ['OPENAI_BASE_URL'] = proxi_base
    os.environ['OPENAI_API_BASE'] = proxi_base  # для некоторых клиентов/оберток
    print("🔗 Используется ProxiAPI как прокси для OpenAI-совместимого API")

def main():
    """Главная функция приложения"""
    print("🚀 Добро пожаловать в Crew Mentor!")
    print("Система агентов для анализа кода и обучения программированию")
    print("-" * 60)
    
    # Проверяем наличие API ключа
    api_key = os.getenv('OPENAI_API_KEY')
   
    if not api_key or api_key == 'your_openai_api_key_here':
        print("⚠️  ВНИМАНИЕ: Необходимо настроить API ключ!")
        print("1. Скопируйте config.env в .env")
        print("2. Добавьте ваш OpenAI API ключ в .env файл")
        print("3. Перезапустите приложение")
        return
    
    # Пример кода для анализа
    sample_code = """
    function calculateTotal(items) {
        let total = 0
        for(let i = 0; i < items.length; i++) {
            total += items[i].price
        }
        return total
    }
    
    function validateEmail(email) {
        if(email.includes('@')) {
            return true
        }
        return false
    }
    """
    
    print("📝 Анализируем пример кода:")
    print(sample_code)
    print("-" * 60)
    
    try:
        # Создаем агентов
        print("🤖 Создаем агентов...")
        code_analyst = CodeAnalystAgent()
        mentor = MentorAgent()
        test_generator = TestGeneratorAgent()
        
        # Создаем задачи
        print("📋 Создаем задачи для агентов...")
        
        # Задача для анализа кода
        analysis_task = Task(
            description=f"""
            Проанализируйте следующий JavaScript код и предоставьте детальный отчет:
            
            КОД:
            ```javascript
            {sample_code}
            ```
            
            Проанализируйте по критериям:
            1. Стиль кода и читаемость
            2. ESLint правила
            3. Типовые ошибки
            4. Лучшие практики
            5. Предложите улучшения
            """,
            agent=code_analyst.get_agent(),
            expected_output="Детальный отчет анализа кода с оценкой и рекомендациями"
        )
        
        # Задача для наставника
        mentoring_task = Task(
            description="""
            На основе анализа кода создайте обучающие комментарии для начинающего программиста.
            Объясните найденные проблемы простым языком и дайте рекомендации по улучшению.
            """,
            agent=mentor.get_agent(),
            expected_output="Обучающие комментарии с объяснениями и мотивацией",
            context=[analysis_task]
        )
        
        # Задача для генерации тестов
        test_task = Task(
            description=f"""
            Создайте юнит-тесты для следующего кода используя Jest:
            
            КОД:
            ```javascript
            {sample_code}
            ```
            
            Включите тесты для:
            1. Основной функциональности
            2. Граничных случаев
            3. Обработки ошибок
            4. Различных входных данных
            """,
            agent=test_generator.get_agent(),
            expected_output="Полный набор юнит-тестов с комментариями",
            context=[analysis_task]
        )
        
        # Создаем команду агентов
        print("👥 Формируем команду агентов...")
        crew = Crew(
            agents=[
                code_analyst.get_agent(),
                mentor.get_agent(),
                test_generator.get_agent()
            ],
            tasks=[analysis_task, mentoring_task, test_task],
            verbose=True
        )
        
        # Запускаем выполнение
        print("🎯 Запускаем анализ кода...")
        print("=" * 60)
        
        result = crew.kickoff()
        
        print("=" * 60)
        print("✅ Анализ завершен!")
        print("\n📊 РЕЗУЛЬТАТЫ:")
        print(result)
        
    except Exception as e:
        print(f"❌ Ошибка при выполнении: {e}")
        print("Проверьте настройки API ключа и зависимости")

def demo_individual_agents():
    """Демонстрация работы отдельных агентов"""
    print("\n🔧 ДЕМОНСТРАЦИЯ ОТДЕЛЬНЫХ АГЕНТОВ")
    print("-" * 60)
    
    # Пример кода с ошибками
    buggy_code = """
    function getUserData(userId) {
        var user = fetch('/api/users/' + userId)
        return user.name
    }
    
    function processItems(items) {
        items.forEach(function(item) {
            if (item.price > 100) {
                console.log('Expensive item: ' + item.name)
            }
        })
    }
    """
    
    try:
        # Анализ кода
        analyst = CodeAnalystAgent()
        analysis_result = analyst.analyze_code(buggy_code, "javascript")
        print("🔍 Анализ кода:")
        print(f"Задача: {analysis_result['task_description'][:200]}...")
        
        # Наставничество
        mentor = MentorAgent()
        mentoring_result = mentor.create_mentoring_feedback("Анализ показал несколько проблем...", "beginner")
        print("\n👨‍🏫 Наставничество:")
        print(f"Задача: {mentoring_result['task_description'][:200]}...")
        
        # Генерация тестов
        test_gen = TestGeneratorAgent()
        test_result = test_gen.generate_unit_tests(buggy_code, "javascript", "jest")
        print("\n🧪 Генерация тестов:")
        print(f"Задача: {test_result['task_description'][:200]}...")
        
    except Exception as e:
        print(f"❌ Ошибка в демонстрации: {e}")

if __name__ == "__main__":
    main()
    
    # Дополнительная демонстрация
    demo_individual_agents()