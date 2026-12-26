# Code Review Report — Лабораторная работа №2

**ФИО:** Ушаков Роман Сергеевич
**Группа:** 6312
**Вариант:** Y

## Исходный код

Публичный учебный файл `sample_calculator.py` из репозитория `agno-agi/agno`:
https://github.com/agno-agi/agno/blob/main/cookbook/01_showcase/01_agents/code_review/examples/sample_calculator.py

Файл содержит намеренно внедрённые ошибки и используется для тестирования систем автоматического code review [citation:3].

---

## Замечания

### 1. Деление на ноль без проверки

**Файл:** `sample_calculator.py`, метод `divide`
**Тип проблемы:** потенциальная ошибка времени выполнения (RuntimeError)
**Описание:** Метод `divide` выполняет `a / b` без проверки `b == 0`. При вызове `calc.divide(10, 0)` программа упадёт с `ZeroDivisionError`.
**Исправление:**
```python
# До
def divide(self, a, b):
    result = a / b
    self.history.append(f"{a} / {b} = {result}")
    return result

# После
def divide(self, a, b):
    if b == 0:
        raise ValueError("Деление на ноль невозможно")
    result = a / b
    self.history.append(f"{a} / {b} = {result}")
    return result