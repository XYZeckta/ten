gitHub = "https://github.com/XYZeckta/ten.git"
history = []

def add_to_history(num1, num2, operation, result):
    history.append(f"{num1} {operation} {num2} = {result}")

def show_history():
    if not history:
        print("\nИстория вычислений пуста.")
    else:
        print("\n" + "=" * 50)
        print("ИСТОРИЯ ВЫЧИСЛЕНИЙ:")
        print("-" * 50)
        for i, entry in enumerate(history, 1):
            print(f"{i}. {entry}")
        print("=" * 50)


def get_number(prompt):
    while True:
        try:
            number = float(input(prompt))
            return number
        except ValueError:
            print("Ошибка: Введите корректное число!")


def get_operation():
    valid_operations = ['+', '-', '*', '/']
    
    while True:
        operation = input("Выберите операцию (+, -, *, /): ").strip()
        
        if operation in valid_operations:
            return operation
        else:
            print("Ошибка: Некорректная операция! Используйте: +, -, *, /")


def calculate(num1, num2, operation):
    try:
        if operation == '+':
            result = num1 + num2
        elif operation == '-':
            result = num1 - num2
        elif operation == '*':
            result = num1 * num2
        elif operation == '/':
            if num2 == 0:
                return None, "Ошибка: Деление на ноль."
            result = num1 / num2
        else:
            return None, "Ошибка: Неизвестная операция."
        
        return result, None
    except Exception as e:
        return None, f"Ошибка: {str(e)}"


def continue_calculation():
    while True:
        choice = input("\nХотите продолжить? (да/нет): ").strip().lower()
        
        if choice in ['да', 'lf', 'yes', 'y', 'д']:
            return True
        elif choice in ['нет', 'ytn', 'no', 'n', 'н']:
            return False
        else:
            print("Введите 'да' или 'нет'")


def print_banner():
    banner = """
    ╔════════════════════════════════════╗
    ║         КОНСОЛЬНЫЙ КАЛЬКУЛЯТОР     ║
    ║        Поддерживает: + - * /       ║
    ║        С сохранением истории       ║
    ╚════════════════════════════════════╝
    """
    print(banner)

def main():
    print_banner()
    
    while True:
        print("\n" + "-" * 40)
        num1 = get_number("Введите первое число: ")
        operation = get_operation()
        num2 = get_number("Введите второе число: ")
        result, error = calculate(num1, num2, operation)
        
        if error:
            print(f"\n❌ {error}")
        else:
            print(f"\n✅ Результат: {result}")
            add_to_history(num1, num2, operation, result)
        
        if not continue_calculation():
            break
    
    show_history()
    
    print(f"\nРепозиторий проекта: {gitHub}")
    print("Спасибо за использование калькулятора!")


if __name__ == "__main__":
    main()
