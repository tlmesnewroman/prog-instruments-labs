# Code Review Report — Лабораторная работа №2

ФИО: Ушаков Роман Сергеевич
Группа: 6312
Вариант: 61

## Исходный код
sample_calculator.py из репозитория agno-agi/agno:
https://github.com/agno-agi/agno/blob/main/cookbook/01_showcase/01_agents/code_review/examples/sample_calculator.py

## Замечания

### 1. Деление на ноль
Тип: потенциальная ошибка (ZeroDivisionError)
Описание: метод divide не проверяет b == 0.
Исправление: добавить проверку if b == 0: raise ValueError.

### 2. Бесконечная рекурсия в factorial
Тип: переполнение стека (RecursionError), отсутствие базового случая.
Описание: factorial вызывает себя без условия остановки.
Исправление: добавить if n <= 1: return 1.

### 3. Утечка файлового дескриптора
Тип: нарушение управления ресурсами.
Описание: open() без закрытия в save_history_to_file.
Исправление: использовать with open(...) as f.

### 4. SQL-инъекция
Тип: уязвимость безопасности (SQL Injection).
Описание: f-строка в process_calculation подставляет ввод без параметризации.
Исправление: использовать параметризованный запрос с placeholders.

### 5. eval() на пользовательском вводе
Тип: уязвимость (Code Injection).
Описание: calculate_from_input вызывает eval() на вводе пользователя.
Исправление: заменить на ast.parse + безопасный eval с пустым __builtins__.

### 6. Мутабельный аргумент по умолчанию
Тип: ловушка Python (Mutable Default Argument).
Описание: batch_calculate(operations, results=[]).
Исправление: results=None, внутри if results is None: results = [].

### 7. Пустой список в calculate_average
Тип: потенциальная ошибка (ZeroDivisionError).
Описание: деление на len(numbers) без проверки.
Исправление: if not numbers: raise ValueError.

### 8. Off-by-one в find_max
Тип: логическая ошибка.
Описание: range(1, len(numbers) + 1) выходит за пределы списка.
Исправление: range(1, len(numbers)).

### 9. Логирование секретов
Тип: утечка конфиденциальной информации.
Описание: в лог выводятся DB_PASSWORD и API_KEY.
Исправление: убрать пароли и ключи из логов.

### 10. Отсутствие super().__init__()
Тип: нарушение наследования.
Описание: AdvancedCalculator.__init__ не вызывает super().__init__().
Исправление: добавить super().__init__() в начало __init__.

## Вывод
10 проблем: 4 критические, 4 высокие, 2 средние. Рекомендация: Changes Requested.