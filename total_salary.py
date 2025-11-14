def total_salary(path):
    """
    Аналізує файл із зарплатами розробників та повертає:
    - загальну суму зарплат
    - середню зарплату
    
    Формат файла:
    <ім'я>,<зарплата>
    """
    try:
        total = 0
        count = 0

        with open(path, "r", encoding="utf-8") as file:
            for line in file:
                # Пропускаємо порожні рядки
                if not line.strip():
                    continue

                try:
                    name, salary_str = line.strip().split(",")
                    salary = int(salary_str)
                except ValueError:
                    # Якщо рядок некоректний — просто пропускаємо його
                    continue

                total += salary
                count += 1

        if count == 0:
            return 0, 0

        average = total / count
        return total, average

    except FileNotFoundError:
        print(f"Файл не знайдено: {path}")
        return 0, 0
