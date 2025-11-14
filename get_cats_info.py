def get_cats_info(path):
    """
    Зчитує файл із даними про котів та повертає список словників.
    
    Формат кожного рядка:
    <id>,<name>,<age>
    
    Повертає:
    [
        {"id": "...", "name": "...", "age": "..."},
        ...
    ]
    """
    cats = []

    try:
        with open(path, "r", encoding="utf-8") as file:
            for line in file:
                # Пропускаємо порожні рядки
                if not line.strip():
                    continue

                try:
                    cat_id, name, age = line.strip().split(",")
                except ValueError:
                    # Якщо рядок некоректний — пропускаємо
                    continue

                cats.append({
                    "id": cat_id,
                    "name": name,
                    "age": age
                })

        return cats

    except FileNotFoundError:
        print(f"Файл не знайдено: {path}")
        return []
