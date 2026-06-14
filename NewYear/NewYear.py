import time
import os
import random

# Попробуем подключить colorama для Windows (если есть)
try:
    import colorama
    colorama.init()
    HAS_COLOR = True
except Exception:
    HAS_COLOR = False

TREE = [
    "       *       ",
    "      ***      ",
    "     *****     ",
    "    *******    ",
    "   *********   ",
    "  ***********  ",
    " ************* ",
    "***************",
    "      |||      ",
    "      |||      "
]

COLORS = {
    'R': "\033[31m",  # Красный
    'G': "\033[32m",  # Зелёный
    'Y': "\033[33m",  # Жёлтый
    'B': "\033[34m",  # Синий
    'M': "\033[35m",  # Пурпурный
    'C': "\033[36m",  # Голубой
    'W': "\033[37m"   # Белый
}
RESET = "\033[0m" if HAS_COLOR else ""

def clear_console():
    """Очищает консоль."""
    os.system('cls' if os.name == 'nt' else 'clear')

def make_empty_lights(tree):
    """Создаёт сетку lights размером под TREE (False = выключена)."""
    rows = len(tree)
    cols = max(len(r) for r in tree)
    return [[False for _ in range(cols)] for _ in range(rows)]

def print_tree(lights):
    """Отображает ёлку с гирляндой (lights — сетка того же размера, что и TREE)."""
    for i, row in enumerate(TREE):
        line = ""
        for j, char in enumerate(row):
            if char == '*':
                # защитимся на всякий случай: индексы в пределах
                if i < len(lights) and j < len(lights[i]) and lights[i][j]:
                    color_key = random.choice(list(COLORS.keys()))
                    color_code = COLORS[color_key] if HAS_COLOR else ""
                    line += f"{color_code}*{RESET}"
                else:
                    line += "*"
            else:
                line += char
        print(line)

def main():
    lights = make_empty_lights(TREE)

    try:
        while True:
            clear_console()

            # Случайное переключение лампочек — пробегаем по всей сетке, но светим только там, где в TREE стоит '*'
            rows = len(TREE)
            cols = max(len(r) for r in TREE)
            for i in range(rows):
                for j in range(cols):
                    # включаем/выключаем только с заданной вероятностью
                    if random.random() < 0.30:
                        lights[i][j] = random.choice([True, False])

            print_tree(lights)
            time.sleep(0.2)

    except KeyboardInterrupt:
        print("\nАнимация завершена.")

if __name__ == "__main__":
    # Подсказка пользователю: если на Windows цвета не работают, установить colorama
    if os.name == 'nt' and not HAS_COLOR:
        print("На Windows для поддержки цветов установите пакет colorama: pip install colorama")
        time.sleep(1.5)
    main()
