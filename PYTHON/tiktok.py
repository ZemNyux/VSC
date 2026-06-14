import platform
import socket
import time
import os
import random


def show_system_info():
    print("Информация о компьютере:")
    print(f"Имя компьютера: {socket.gethostname()}")
    print(f"Имя пользователя: {socket.getfqdn()}")
    print(f"Операционная система: {platform.system()}")
    print(f"Версия ОС: {platform.version()}")
    print(f"Архитектура системы: {platform.architecture()[0]}")
    print(f"Процессор: {platform.processor()}")
    print (f"Платформа: {platform.platform()}")

if __name__ == "__main__":
    show_system_info()
-----------------------------------
import math
from turtle import *

def hearta(k):
    return 15 * math.sin(k) ** 3
    
def heartb(k):
    return 12 * math.cos(k) - 5 * math.cos(2 * k) - 2 * math.cos(3 * k) - math.cos(4 * k)

speed(0)
bgcolor("black")

for i in range(10000):
    x = hearta(i) * 20
    y = heartb(i) * 20
    goto(x, y)
    for j in range(5):
        color("red")
        goto(x, y)
done()
-----------------------------------
import random

vowels = "aeiouy"
consonants = "bcdfghjklmnpqrstvwxyz"

def generate_nickname(min_length, max_length, start_with_vowel=False, use_repeats=True):
    length = random.randint(min_length, max_length)
    nickname = []
    is_vowel_turn = start_with_vowel

    for i in range(length):
        if is_vowel_turn:
            nickname.append(random.choice(vowels))
        else:
            nickname.append(random.choice(consonants))
        is_vowel_turn = not is_vowel_turn

        # Добавляем повторяющийся символ с вероятностью 20%
        if use_repeats and nickname and random.random() < 0.2:
            nickname.append(nickname[-1])

    # Преобразуем список в строку и делаем первую букву заглавной
    nickname = ''.join(nickname).capitalize()
    return nickname

is_potok = "да"

while is_potok.lower() == "да":
    try:
        min_length = int(input("Введите минимальную длину никнейма: "))
        max_length = int(input("Введите максимальную длину никнейма: "))
        if min_length > max_length or min_length <= 0 or max_length <= 0:
            print("Минимальная длина должна быть меньше или равна максимальной, и обе должны быть больше 0.")
            continue

        print("Сгенерированный никнейм:", generate_nickname(min_length, max_length, use_repeats=True))
    except ValueError:
        print("Ошибка: введите числовое значение.")
        continue

    is_potok = input("Хотите продолжить? (да/нет): ")
-----------------------------------