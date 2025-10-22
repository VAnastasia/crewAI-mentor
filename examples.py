"""
Примеры использования агентов Crew Mentor
"""

from code_analyst import CodeAnalystAgent
from mentor_agent import MentorAgent
from test_generator import TestGeneratorAgent
from crewai import Task, Crew


def example_html_analysis():
    """Пример анализа HTML кода"""
    html_code = """
    <!DOCTYPE html>
    <html>
    <head>
        <title>My Page</title>
    </head>
    <body>
        <div class="container">
            <h1>Welcome</h1>
            <p>This is a paragraph</p>
            <img src="image.jpg" alt="">
            <script>
                function showAlert() {
                    alert('Hello World')
                }
            </script>
        </div>
    </body>
    </html>
    """
    
    analyst = CodeAnalystAgent()
    return analyst.analyze_code(html_code, "html")


def example_css_analysis():
    """Пример анализа CSS кода"""
    css_code = """
    .container {
        width: 100%;
        margin: 0 auto;
        padding: 20px;
    }
    
    h1 {
        color: blue;
        font-size: 24px;
    }
    
    .button {
        background-color: #007bff;
        color: white;
        border: none;
        padding: 10px 20px;
        cursor: pointer;
    }
    """
    
    analyst = CodeAnalystAgent()
    return analyst.analyze_code(css_code, "css")


def example_javascript_analysis():
    """Пример анализа JavaScript кода"""
    js_code = """
    function calculateTotal(items) {
        let total = 0;
        for (let i = 0; i < items.length; i++) {
            total += items[i].price;
        }
        return total;
    }
    
    function validateEmail(email) {
        if (email.includes('@')) {
            return true;
        }
        return false;
    }
    
    // Использование функций
    const items = [
        { name: 'Apple', price: 1.50 },
        { name: 'Banana', price: 0.80 }
    ];
    
    const total = calculateTotal(items);
    console.log('Total:', total);
    """
    
    analyst = CodeAnalystAgent()
    return analyst.analyze_code(js_code, "javascript")


def example_mentoring_session():
    """Пример сессии наставничества"""
    analysis_result = "Код содержит несколько проблем: отсутствие обработки ошибок, неоптимальные циклы, слабая валидация email"
    
    mentor = MentorAgent()
    return mentor.create_mentoring_feedback(analysis_result, "beginner")


def example_test_generation():
    """Пример генерации тестов"""
    js_code = """
    function add(a, b) {
        if (typeof a !== 'number' || typeof b !== 'number') {
            throw new Error('Both arguments must be numbers');
        }
        return a + b;
    }
    
    function divide(a, b) {
        if (b === 0) {
            throw new Error('Division by zero is not allowed');
        }
        return a / b;
    }
    """
    
    test_gen = TestGeneratorAgent()
    return test_gen.generate_unit_tests(js_code, "javascript", "jest")


def example_full_workflow():
    """Пример полного рабочего процесса"""
    sample_code = """
    function processUserData(userData) {
        if (!userData) {
            return null;
        }
        
        const processedData = {
            name: userData.name.trim(),
            email: userData.email.toLowerCase(),
            age: parseInt(userData.age)
        };
        
        return processedData;
    }
    """
    
    # Создаем агентов
    analyst = CodeAnalystAgent()
    mentor = MentorAgent()
    test_gen = TestGeneratorAgent()
    
    # Создаем задачи
    analysis_task = Task(
        description=f"Проанализируйте код: {sample_code}",
        agent=analyst.get_agent(),
        expected_output="Анализ кода с рекомендациями"
    )
    
    mentoring_task = Task(
        description="Создайте обучающие комментарии на основе анализа",
        agent=mentor.get_agent(),
        expected_output="Обучающие материалы",
        context=[analysis_task]
    )
    
    test_task = Task(
        description=f"Создайте тесты для кода: {sample_code}",
        agent=test_gen.get_agent(),
        expected_output="Набор юнит-тестов",
        context=[analysis_task]
    )
    
    # Создаем команду
    crew = Crew(
        agents=[analyst.get_agent(), mentor.get_agent(), test_gen.get_agent()],
        tasks=[analysis_task, mentoring_task, test_task],
        verbose=True
    )
    
    return crew


if __name__ == "__main__":
    print("📚 Примеры использования Crew Mentor")
    print("=" * 50)
    
    print("\n1. Анализ HTML кода:")
    html_example = example_html_analysis()
    print(f"Задача: {html_example['task_description'][:100]}...")
    
    print("\n2. Анализ CSS кода:")
    css_example = example_css_analysis()
    print(f"Задача: {css_example['task_description'][:100]}...")
    
    print("\n3. Анализ JavaScript кода:")
    js_example = example_javascript_analysis()
    print(f"Задача: {js_example['task_description'][:100]}...")
    
    print("\n4. Сессия наставничества:")
    mentor_example = example_mentoring_session()
    print(f"Задача: {mentor_example['task_description'][:100]}...")
    
    print("\n5. Генерация тестов:")
    test_example = example_test_generation()
    print(f"Задача: {test_example['task_description'][:100]}...")
    
    print("\n6. Полный рабочий процесс:")
    workflow = example_full_workflow()
    print("Команда агентов создана и готова к работе!")
