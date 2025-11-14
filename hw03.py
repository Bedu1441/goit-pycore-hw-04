import sys
from pathlib import Path

from colorama import init, Fore, Style


def print_directory_tree(root: Path, prefix: str = ""):
    """
    Рекурсивно виводить структуру директорії у вигляді дерева.

    root   — Path до поточної директорії
    prefix — префікс (відступ) для візуального оформлення
    """

    # Отримуємо вміст директорії, спочатку папки, потім файли
    try:
        entries = sorted(
            root.iterdir(),
            key=lambda p: (p.is_file(), p.name.lower())
        )
    except PermissionError:
        print(prefix + Fore.RED + "[Доступ заборонено]" + Style.RESET_ALL)
        return

    total = len(entries)

    for index, entry in enumerate(entries):
        is_last = index == total - 1
        connector = "┗━ " if is_last else "┣━ "

        if entry.is_dir():
            # Папка — інший колір
            print(
                f"{prefix}{connector}"
                f"{Fore.CYAN}{entry.name}{Style.RESET_ALL}/"
            )
            # Для дочірніх елементів формуємо новий префікс
            new_prefix = prefix + ("   " if is_last else "┃  ")
            print_directory_tree(entry, new_prefix)
        else:
            # Файл — інший колір
            print(
                f"{prefix}{connector}"
                f"{Fore.GREEN}{entry.name}{Style.RESET_ALL}"
            )


def main():
    # Ініціалізація colorama
    init(autoreset=True)

    # Перевірка аргументів командного рядка
    if len(sys.argv) != 2:
        print("Використання: python hw03.py <шлях_до_директорії>")
        sys.exit(1)

    directory_path = Path(sys.argv[1]).expanduser()

    # Перевірка, що шлях існує
    if not directory_path.exists():
        print(Fore.RED + f"Помилка: шлях не існує: {directory_path}" + Style.RESET_ALL)
        sys.exit(1)

    # Перевірка, що це директорія
    if not directory_path.is_dir():
        print(Fore.RED + f"Помилка: це не директорія: {directory_path}" + Style.RESET_ALL)
        sys.exit(1)

    print(Fore.YELLOW + f"Структура директорії: {directory_path}" + Style.RESET_ALL)
    print_directory_tree(directory_path)


if __name__ == "__main__":
    main()
