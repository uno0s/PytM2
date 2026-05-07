import os

surname = os.environ.get("BARANETS")

if surname:
    print(f"\033[32mЗнайдено змінну BARANETS: {surname}\033[0m")
else:
    print("\033[31mПомилка: Системну змінну BARANETS не знайдено.\033[0m")