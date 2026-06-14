#-----------------------------------
# text = "Hello World!"
# print (type(text))
# #print() - вивесто в консоль
# #type()- вивести тип даних
# num_1 = 15
# print(type(num_1))
#-----------------------------------
# text = "Hello\nWorld"
# print (text)

# \ back
# / 
#-----------------------------------
# print ("hello\nworld")    \n - нова строка
# print ("hello\tworld")
# print ("hello\rworld")
# print ("hello\vworld")
# print ("hell\"o world")
# print ("worl'd")
# print ('world')
#-----------------------------------
# x = "hello"
# q = "world"
# print(x)
# print(x,x)
# print(x+q)
#-----------------------------------
# x = "hello"
# q = "world"
# w = x+q
# print(x)
# print(q)
# print(w*666)
#-----------------------------------
# x = "hello world"
# print(len(x))
# print(x[6]) # 6 буква
# print(x[-2]) # віднімаєм від спочатку и починаємо  з кінця слова
# print(x[0:5]) # від 0 до 5 букви
# print(x[:5])
# print(x[2:7])
# print(x[2:-2])
# print(x[1:])
#-----------------------------------
# x = "hello world"
# print(x[2:9:2]) # остання два це парні число визначає 3,7 ... не враховує
# print(x[::-1]) # задом наперед
#-----------------------------------
# print("Hello","\nworld")
# print("Hello", "World", sep = "\n")
# print("Hello", "World", end = "\t") #end - описує значення яке приймає в кінці функція print
# print("IT STEP")
#-----------------------------------
# ----ОПЕРАТОРИ-----
#-----------------------------------
#input - приймає значення і виводе їх
# name = input("print your name - ") 
# print("student name - ", name)
#-----------------------------------
# name = input("print your name - ") 
# age = input ("your age - ")
# print("student name - ", name, "student age - ", age )
# print(age * 5)
#-----------------------------------
# print (2 ** 3) # * - множення, ** - степінь
# print (2+3)
# print(2.2 + 3.3)
# print(2. + 3) # 2. - після точки нуль іде
# print(5-2)
# print(7-3.4)
# print(7.-4)
# print(10/2) #операція ділення завжди дробові числа будуть - float
# print(10.0/2)
# print(5*2)
# print(5.0*2)
#-----------------------------------
# print(2 ** 3)
# print(2 ** 3.)
# print(2. ** 3)
# print(2. ** 3.0)
#-----------------------------------
# print(6 // 3) #ділення
# print(6. // 3)
# print(6 // 3.)
# print(6. // 3.)
# print(8 // 3)
# print(8. // 3)
# print(6 // 4)
#-----------------------------------
# print(12 % 4.5) # 12 // 4,5 = 2,0 | 2,0 * 4,5 = 9,0 | 12 - 9,0 = 3,0
#-----------------------------------
# print(2 + 3 * 5)
# print(9 % 6 % 2)
# print(2 ** 2 ** 3)
#-----------------------------------
#----ЗМІННІ-----
#ім'я змінних завжди з маленьких літер цифр ...
#ім'я змінної починаєтся з літери
#символ підкреслення це літера
#великі маленькі літери це різні
#ім'я змінної не збігається з зарезервованими словами
#False, None, True, and, as, break, class, continue, def, del, if, else, elif, except, try, for, finally, while, lambda, with, raise, return, not, or, is, import, in, pass - заборонені назви змінних \/ 
#LamBda - исключение 
#NumStudent
#-----------------------------------
# var = 1
# print(var)
# var = var + 1
# print(var)
#-----------------------------------
# var = 100
# var = 200 + 300
# print(var)
#-----------------------------------
# a = 3.0
# b = 4.0
# c = (a ** 2 + b ** 2) ** 0.5
# print("c = ", c)
#-----------------------------------
# x = 1
# sheep = 1
# x = x * 2 #змінна = змінна оператор вираз
# sheep += 1 #змінна оператор = вираз
# print(x)
# print(sheep)
#-----------------------------------
# i = i + 2 * j => i += 2 * j
# var = var / 2 => var /= 2
# rem = rem % 10 => rem %= 10
# j = j - (i + var + rem) => j -= (i + var + rem)
# x = x ** 2 => x** = 2
#-----------------------------------
#-------ПЕРЕТВОРЕННЯ ЧИСЕЛ----------
#-----------------------------------
# x = 5
# print(type(x)) #класс тайпа int так як ціло число
#-----------------------------------
# age = input ("print age - ")
# print(type(age)) #тут вже тип даних str
#-----------------------------------
# x = 5
# print(type(x))
# age = input ("print age - ")
# num_age = int(age)
# print(type(num_age))
# print(num_age * 5)
#-----------------------------------
# num_a = int(input("print num a - "))
# num_b = int(input("print num b - "))
# print("sum a+b = ", num_a + num_b)
#-----------------------------------
# num_a = int(input("print your date birthday - "))
# num_b = int(input("print your mmr_dota2 or rang_brawlstars - "))
# print("sum a+b = ", num_a + num_b)
#-----------------------------------
#              Домашне завдання 
#        Модуль 2. Змінні та типи даних
#              Завдання 1:
# a = int(input("Введіть перше число: "))

# b = int(input("Введіть друге число: "))

# c = int(input("Введіть третє число: "))


# print("Сума чисел", a + b + c)

# print("Добуток чисел", a * b * c)
#-----------------------------------
#              Завдання 2:
# Salary = float(input("Введіть зарплату за місяць: "))
# Credit = float(input("Введіть суму місячного платежу за кредитом у банку: "))
# Сommunal = float(input("Введіть заборгованість за комунальні послуги: "))

# Remainder = Salary - Credit - Сommunal

# print("Сума, що залишиться після всіх виплат: ", Remainder)
#-----------------------------------
#              Завдання 3:
# a = float(input('Диагональ a = '))

# b = float(input('Диагональ b = '))

# print(f"S = (a·b)/2 = {(a*b)/2}")
#-----------------------------------
#           Модуль 1. Вступ до Python
#          Тема "Алгоритми". Частина 2
# print("To be")
# print("or not")
# print("to be")

# print('"Life is what happens')
# print('       when')
# print("             you're busy making other plans\"")
# print('                                John Lennon')
#-----------------------------------
            # Модуль 2. Змінні та типи даних
            #         Завдання 1
# a = int(input("Введіть перше число: "))

# b = int(input("Введіть друге число: "))

# print("Сума чисел", a + b)
# print("Різниця чисел", a - b)
# print("Добуток чисел", a * b)
#-----------------------------------
#                     Завдання 2
# value = int(input("Введіть число: "))
# percent = int(input("Введіть відсоток: "))

# result = (value * percent) / 100

# print("Відповідь", result )
#-----------------------------------
#                     Завдання 3
# length = int(input("Введіть довжину прямокутника: "))

# width = int(input("Введіть ширину прямокутника: "))

# area = length * width

# print("Площа прямокутника: ", area)
#-----------------------------------
# print("1==1", 1==1) #TRUE
# print("1==2", 1==2) #FALSE
# #none

# print("2<1", 2<1)
# print("2<3", 2<3)

# print("2", 2<1)
# print("2<3", 2<3)

# print("2>=1", 2>=1)
# print("2>=2", 2>=2)
# print("2>=3", 2>=3)
# print("2<=1", 2>=1)
# print("2<=2", 2>=2)
# print("2<=3", 2>=3)
#-----------------------------------
# print(type(1==1))

# #   типи данних
# # bool() - логічні
# # int() - числові
# # float() -дробові

# print(int(1==1)) #TRUE = 1
# print(int(1==2)) #FALSE = 0

# print(bool(""))
# print(bool(0.0))
# print(bool(None))
# print(bool("it step"))
# print(bool(666))
#-----------------------------------
#            ОПЕРАТОРИ
# competent = True
# responsible = False
# print(competent or responsible)

# competent = False
# responsible = True
# print(competent or responsible)

# competent = False
# responsible = False                 # Завжди два елемента False - буде False
# print(competent or responsible)

# competent = True
# responsible = True                      # Завжди два елемента True - буде True
# print(competent or responsible)
#-----------------------------------
# var = True 
# print(var) #True
# print(not var) #False
# print(not(not var)) #True
#-----------------------------------
#            Модуль 2. Змінні та типи даних
#                      Завдання 1
# numer = int(input("Введіть двозначне число: "))

# first_class = numer // 10  
# second_class = numer % 10

# print(first_class)
# print(second_class)
#-----------------------------------
#                      Завдання 2
# numer = int(input("Введіть тризначне число: "))

# first_class = numer // 100
# second_class = (numer // 10) % 10
# third_class = numer % 10

# print(first_class)
# print(second_class)
# print(third_class)

# summa = first_class + second_class + third_class
# print(summa)
#-----------------------------------
#                      Завдання 3
# first_num = input("Введіть першу цифру: ")
# second_num = input("Введіть другу цифру: ")

# num = first_num + second_num

# print(num)
#-----------------------------------
#                      Завдання 4
# temperature_celsius = int(input("Введіть температуру за шкалою Цельсія: "))

# temperature_fahrenheit = (temperature_celsius * 9/5) + 32

# print(temperature_fahrenheit)
#-----------------------------------
# від вчителя відповіді

# Завдання 1
# num = input("print num")
# print(num[0], num[1], sep="\n")
#-----------------------------------
# Завдання 2
# num = input("print num")
# print(num[0])
# print(num[1])

# , num[1],num [2], int(num[0])+int(num[1])+int(num[2]),sep="\n")
#-----------------------------------
# Завдання 3
# print(input("print num 1"), input("print num 2"), sep="")
#-----------------------------------
#           Модуль 2. Змінні та типи даних
#                       Частина 2
#                       Завдання 1
# a1 = input("Введіть першу цифру: ")
# a2 = input("Введіть другу цифру: ")
# a3 = input("Введіть третю цифру: ")

# result_number = int(a1 + a2 + a3)

# print("Сформоване число:", result_number)
#-----------------------------------
#                       Завдання 2
# number = input("Введіть число з чотирьох цифр: ")

# result = int(number[0]) * int(number[1]) * int(number[2]) * int(number[3])

# print("Добуток цифр:", result)
#-----------------------------------
#                       Завдання 3
# meters = float(input("Введіть кількість метрів: "))

# centimeters = meters * 100
# decimeters = meters * 10
# millimeters = meters * 1000
# miles = meters / 1609.34  # 1 миля ≈ 1609.34 метрів

# print(meters, "метрів", "=", centimeters, "сантиметрів")
# print(meters, "метрів", "=", decimeters,  "дециметрів")
# print(meters, "метрів", "=", millimeters, "міліметрів")
# print(meters, "метрів", "=", miles,       "миль")
#-----------------------------------
#                        Завдання 4
# base_size = float(input("Введіть розмір основи трикутника (в метрах): "))
# height_size = float(input("Введіть розмір висоти трикутника (в метрах): "))

# area = base_size * height_size / 2

# print("Площа трикутника", area)
#-----------------------------------
#                        Завдання 5
# number = input("Введіть чотиризначне число: ")

# reversed_number = number[::-1]

# print("Перевернуте число:", reversed_number)
#-----------------------------------
#                      ЛОГІКА
#int float -  перетворити число та отримати його 
#Логіка -- булове тип даних True or False
# =, >, <, >=, <=, !=
#операції - and or not
#and - логічне множення
#-----------------------------------
# _КОНСТАНТА_ (WEATHER, TIME, MOOD.....)І ВОНА НЕ ЗМІНЮЄТСЯ, В ПАЙТОНІ ЇЇ НЕ МАЄ, ВОНА Є В С++
# weather = "sunny"
# money = 80
# time = 60
# mood = "good"
# health = "good"


# health_user = input("Are you feeling well now? ")
# weather_user = input("Weather is sunny? ")
# time_user = int(input("What time is it now? "))
# money_user = int(input("How much money? "))
# mood_user = input("How do you feel, good or not? ")

# if (mood_user == mood or weather_user == weather) and (money_user >= money or time_user >= time) and health_user == health:
#         print("Go to the academy")
# else:
#         print("Stay at home")
#-----------------------------------
# or - якщо одне з всіх є приняло значення тру тогді всі інші будуть тру
#-----------------------------------
# в C++ ELIF IF
# weather = "sunny"
# money = 80
# time = 60
# mood = "good"
# health = "good"


# health_user = input("Are you feeling well now? ")
# weather_user = input("Weather is sunny? ")
# time_user = int(input("What time is it now? "))
# money_user = int(input("How much money? "))
# mood_user = input("How do you feel, good or not? ")

# if (mood_user == mood or weather_user == weather) and (money_user >= money or time_user >= time) and health_user == health:
#         print("Go to the academy")
# elif health_user == "good": #якщо не виконується if
#         print ("lets go, health")
# else:
#         print("Stay at home") #якщо не виконується elif
#-----------------------------------
# car_speed = 130
# motorcycle_speed = 100 
# if car_speed > motorcycle_speed:
#     print("car is faster")
#     motorcycle_speed += 50
# elif motorcycle_speed > car_speed:
#     print("motorcycle is faster")
#     motorcycle_speed += 50
# else:
#     print("motorcycle fasterand car are equally fast")
#-----------------------------------
#                       Завдання 1
# number = int(input("Введіть число: "))

# if number / 2 == 0:
#     print(number, "Even number")
# else:
#     print(number, "Odd number")
#-----------------------------------
#                       Завдання 2
# number = int(input("Введіть число: "))

# if number / 7 == 0:
#     print(number, "Number is a multiple of 7")
# else:
#     print(number, "Number is not a multiple of 7")
#-----------------------------------
#                     Завдання 3 та 4
# number1 = int(input("Введіть перше число: "))
# number2 = int(input("Введіть друге число: "))

# min_number = min(number1, number2)
# max_number = max(number1, number2)

# print("Максимальне число: ", max_number)

# print("мінімальне число: ", min_number)
#-----------------------------------
#                    Завдання 5
# number1 = float(input("Введіть перше число: "))
# number2 = float(input("Введіть друге число: "))

# user = input("Вкажіть яку хочете провести операцію, на вибір сума, різниця, добуток та середньоарифметичне  : ")

# if user == "сума":
#     result = number1 + number2
#     print("Сума чисел: ", result)
# elif user == "різниця":
#     result = number1 - number2
#     print("Різниця чисел: ", result)
# elif user == "середньоарифметичне ":
#     result = (number1 + number2) / 2
#     print("Середньоарифметичне чисел: ", result)
# elif user == "добуток":
#     result = number1 * number2
#     print("Добуток: ", result)
# else:
#     print("Неправильний вибір операції.")
#-----------------------------------
#                           Домашня робота 
#                   Модуль 3. Оператори розгалужень
#                               Завдання 1
# user  = float(input("Введіть перше число: ")) #використання float необхідне для перетворення введених користувачем (числа з десятковими дробами). 
# user1 = float(input("Введіть друге число: "))
# user2 = float(input("Введіть третє число: "))

# user_choice = input("Вкажіть яку хочете провести операцію, на вибір сума всіх трьох чисел (1) та добуток всіх трьох чисел (2): ")

# if user_choice == "1":
#     result = user + user1 + user2
#     print("Сума всіх трьох чисел: ", result)
# elif user_choice == "2":
#     result = user * user1 * user2
#     print("Добуток всіх трьох чисел: ", result)
# else:
#     print("Неправильний вибір операції, повторіть спробу")
#-----------------------------------
#           Домашня робота 
#   Модуль 3. Оператори розгалужень
#           Завдання 1, 2, 3
# user  = float(input("Введіть перше число: ")) #використання float необхідне для перетворення введених користувачем (числа з десятковими дробами). 
# user1 = float(input("Введіть друге число: "))
# user2 = float(input("Введіть третє число: "))

# user_choice = input(
#                                     "Вкажіть яку хочете провести операцію на вибір: "
#     "\n     максимум із всіх трьох чисел (1), мінімум із всіх трьох чисел (2), середньоарифометичне із всіх трьох чисел (3)"
#                                 "\n     сума всіх трьох чисел (4), добуток всіх трьох чисел (5)"
#                                 "\n     Ваша операція: " 
# )

# if user_choice ==   "1":
#     max_user = max(user, user1,  user2)
#     print("Максимальне із всіх трьох чисел: ", max_user)
# elif user_choice == "2":
#     min_user = min(user, user1,  user2)
#     print("Мінімальне із всіх трьох чисел: ",  min_user)
# elif user_choice == "3":
#     arithmetic_average = (user + user1 + user2) / 2
#     print("Середньоарифметичне із всіх трьох чисел: ", arithmetic_average)
# elif user_choice == "4":
#     summa = user + user1 + user2
#     print("Сума всіх трьох чисел: ", summa)
# elif user_choice == "5":
#     dobutok = user * user1 * user2
#     print("Добуток всіх трьох чисел: ", dobutok)
# else:
#     print("Неправильний вибір операції.")
#-----------------------------------
# КР
# a = (input("enter number: "))
# if len(a) == 3:
#     print("good job")
#     a = int(a)
#     if a % 3 == 0 and a%5 == 0 and a%7 == 0 :
#         print("better job")
#     elif a%3 == 0 and a%5 == 0 :
#         print("chislo kratno 3,5")
#     elif a%3 == 0 :
#         print("chislo kratno 3")
#     else:
#         print("worse job")
# else:
#     print("bad job")
#-----------------------------------
#               ЦИКЛ - це повторення интерації, = однораове повторення коду
# WHILE FOR
#-----------------------------------
# num = 1
# while num < 3:
#         print(num, "is greater than 0 and less than 3")
#         num += 1 
#-----------------------------------
# num = 1
# while num < 3:
#         num += 1
#         print(num, "is greater than 0 and less than 3")
#-----------------------------------
# num1 = int(input("print num 1 "))
# num2 = int(input("print num 2 "))
# x = num1 + 1
# sum = 0
# while x < num2:
#     sum += x
#     x += 1
# print("the sum off all int bun between", num1, "and", num2, "is", sum)
#-----------------------------------
# while True:
#     print("i love it step \n")
#-----------------------------------
# num = 0
# while num != 15:
#     num += 2
#     print(num, "is still not 15")
#-----------------------------------
# import time
# num = 0
# while num != 15:
#     num += 2
#     print(num, "is still not 15")
#     time.sleep (0.2)
#     if num == 100:
#         break
#-----------------------------------
# my_string = "i love it step"
# for c in my_string[::-1]: #for - працює для тих команд у яких є літерація тобто повтор
#     print(c)
#-----------------------------------
#                          Завдання 3:
# price = float(input("Введіть вартість однієї ігрової приставки: "))
# quantity = int(input("Введіть кількість приставок: "))
# discount = float(input("Введіть відсоток знижки (%): "))

# choice = input("Що ви хочете порахувати? Введіть 'загальна сума' або 'ціна зі знижкою': ").lower()

# if choice == 'загальна сума':
#     total_price = price * quantity
#     print("Загальна сума замовлення:", total_price "грн")
# elif choice == 'ціна зі знижкою':
#     discounted_price = price * (1 - discount / 100)
#     print("Ціна однієї приставки зі знижкою:", discounted_price, "грн")
# else:
#     print("Неправильний вибір. Введіть 'загальна сума' або 'ціна зі знижкою'.")
#-----------------------------------
#                          Завдання 4:
# file_size_gb = float(input("Введіть розмір файлу в гігабайтах: "))
# speed_bps = float(input("Введіть швидкість інтернет-з'єднання в бітах на секунду: "))

# file_size_bits = file_size_gb * 8 * (1024**3)

# choice = input("Введіть, у яких одиницях хочете дізнатися час ('години', 'хвилини', 'секунди'):

# time_seconds = file_size_bits / speed_bps

# if choice == 'години':
#     time_hours = time_seconds / 3600
#     print("Час завантаження:", time_hours "годин")
# elif choice == 'хвилини':
#     time_minutes = time_seconds / 60
#     print("Час завантаження:", time_minutes: "хвилин")
# elif choice == 'секунди':
#     print("Час завантаження:", time_seconds: "секунд")
# else:
#     print("Неправильний вибір. Введіть 'години', 'хвилини' або 'секунди'.")
#-----------------------------------
#                          Завдання 5:
# hours = int(input("Введіть кількість годин (від 0 до 24): "))

# if 0 <= hours < 6:
#     print("Good Night")
# elif 6 <= hours < 13:
#     print("Good Morning")
# elif 13 <= hours < 17:
#     print("Good Day")
# elif 17 <= hours == 0:
#     print("Good Evening")
# else:
#     print("Неправильне значення годин.")
#-----------------------------------
#                       Модуль 3. Оператори розгалужень
#                                   Частина 2
#                                   Завдання 1:
# day = int(input("Введіть номер дня тижня (1-7): "))

# if day == 1:
#     print("понеділок")
# elif day == 2:
#     print("вівторок")
# elif day == 3:
#     print("середа")
# elif day == 4:
#     print("четвер")
# elif day == 5:
#     print("п'ятниця")
# elif day == 6:
#     print("субота")
# elif day == 7:
#     print("неділя")
# else:
#     print("Некоректний номер дня тижня.")
#-----------------------------------
#                                   Завдання 2:
# month = int(input("Введіть номер місяця (1-12): "))

# if month == 1:
#     print("січень")
# elif month == 2:
#     print("лютий")
# elif month == 3:
#     print("березень")
# elif month == 4:
#     print("квітень")
# elif month == 5:
#     print("травень")
# elif month == 6:
#     print("червень")
# elif month == 7:
#     print("липень")
# elif month == 8:
#     print("серпень")
# elif month == 9:
#     print("вересень")
# elif month == 10:
#     print("жовтень")
# elif month == 11:
#     print("листопад")
# elif month == 12:
#     print("грудень")
# else:
#     print("Некоректний номер місяця.")
#-----------------------------------
#                                   Завдання 3:
# number = int(input("Введіть ціле число: "))

# if number > 0:
#     print("Number is positive")
# elif number < 0:
#     print("Number is negative")
# else:
#     print("Number is equal to zero")
#-----------------------------------
#                                   Завдання 4:
# num1 = int(input("Введіть перше ціле число: "))
# num2 = int(input("Введіть друге ціле число: "))

# if num1 == num2:
#     print("Числа рівні.")
# else:
#     if num1 < num2:
#         print(num1, num2)
#     else:
#         print(num2, num1)
#-----------------------------------
# num = input("Ввeдіть із клавіатури ціле шестизначне число: ")

# if len(num) != 6:
#    print("Помилка")

# else:
#    if (int(num[0]) + int(num[1]) + int(num[2]) == int(num[3]) + int(num[4]) + int(num[5])):
#        print("Щасливе число")
#    else:
#        print("Нещасливе число")
#-----------------------------------
# num = input("Введіть шестизначне число: ")

# if len(num) != 6:
#     print("Помилка")
# else:
#     num2 = num[5] + num[4] + num[2] + num[3] + num[1] + num[0]
#     print(num2)
#-----------------------------------
#isdigit - перевіряє чи це число є числом
#-----------------------------------
# num = input("print num")
# if len (num) == 6 and num.isdigit() == True:
#     if (int(num[0])+int(num[1])+int(num[2]))==(int(num[3])+int(num[4])+int(num[5])):
#         print("Lucky number")
#     else:
#         print("Not lucky")
# else:
#     print("Not num or not 6 symbol")
#-----------------------------------
#                            ЦИКЛИ
# num = 1
# while num > 3:
#     num += 1
#     print(num)
#-----------------------------------
# while True = бескінечний цикл
#-----------------------------------
# for i in range(1, 10): #ramge = дозволяє створити діапазон чисел
#     for j in range(1,10):
#         print(i*j, end = "\t")
# print("/n")
#-----------------------------------
#                           ЦИКЛ - вкладені цикли
#-----------------------------------
# floor = 1
# energy = 70
# print("im on the ", floor, "floor")
# while True != 5:
#     step = 0
#     if floor == 3:
#         print("i will take an elevator")
#         break
#     while step != 20:
#         step += 1
#         energy -= 1
#         if energy == 0:
#             print("Im tired, i will rest a life")
#             energy += 70 #enetgy = energy + 70
#     floor += 1
#     print("now im on the ", floor, "floor")
# print("ive got to the right floor")
#-----------------------------------
#Завдання 1: Показати всі числа у вказаному діапазоні
# num1 = int(input("Введіть перше число: "))
# num2 = int(input("Введіть друге число: "))

# for num in range(num1, num2 + 1):
#     print(num)
#-----------------------------------
#Завдання 2: Показати всі непарні числа у вказаному діапазоні
# num1 = int(input("Введіть перше число: "))
# num2 = int(input("Введіть друге число: "))

# for num in range(num1, num2 + 1):
#     if num / 2 != 0: 
#         print(num)
#-----------------------------------
#Завдання 3: Показати всі парні числа у вказаному діапазоні
# num1 = int(input("Введіть перше число: "))
# num2 = int(input("Введіть друге число: "))

# for num in range(num1, num2 + 1):
#     if num / 2 == 0:  
#         print(num)
#-----------------------------------
# Завдання 4: Потрібно показати всі числа у вказаному діапазоні в порядку убування
# num1 = int(input("Введіть перше число (менше): "))
# num2 = int(input("Введіть друге число (більше): "))

# if num1 < num2:
#     print("Числа в діапазоні (в порядку убування):")
#     for num in range(num2, num1 - 1, -1): 
#         print(num)
# else:
#     print("Помилка: Перше число повинно бути менше другого.")
#-----------------------------------
#                           Модуль 4. Цикли
#                               Завдання 1
# num1 = int(input("Введіть початок діапазону: "))
# num2 = int(input("Введіть кінець діапазону: "))

# for num in range(num1, num2):
#     if num % 7 == 0:
#         print(num)
#-----------------------------------
#                               Завдання 2
# num1 = int(input("Введіть початок діапазону: "))
# num2 = int(input("Введіть кінець діапазону: "))

# print("Всі числа діапазону:")
# for number in range(num1, num2):
#     print(number, num2end=' ')
# print()

# print("Всі числа діапазону в спадному порядку:")
# for number in range(num2, num1 - 1, -1):
#     print(number, num2=' ')
# print()

# print("Числа, кратні 7:")
# for number in range(num1, num2):
#     if number % 7 == 0:
#         print(number, num2=' ')
# print()

# Kilkist_chysel_kratnykh_5 = 0
# for number in range(num1, num2):
#     if number % 5 == 0:
#         Kilkist_chysel_kratnykh_5 += 1

# print("Кількість чисел, кратних 5: ", Kilkist_chysel_kratnykh_5)
#-----------------------------------
#                               Завдання 3
# num1 = int(input("Введіть початок діапазону: "))
# num2 = int(input("Введіть кінець діапазону: "))

# for number in range(num1, num2):
#     if number % 3 == 0 and number % 5 == 0:
#         print("Fizz Buzz")
#     elif number % 3 == 0:
#         print("Fizz")
#     elif number % 5 == 0:
#         print("Buzz")
#     else:
#         print(number)
#-----------------------------------
#                           Модуль 3. Оператори розгалужень
#                           Частина 3
#                           Завдання 1
# num = int(input("Введіть число в діапазоні від 1 до 100: "))

# if num < 1 or num > 100:
#     print("Помилка: число має бути в діапазоні від 1 до 100!")
# else:
#     if num % 3 == 0 and num % 5 == 0:
#         print("Fizz Buzz")
#     elif num % 3 == 0:
#         print("Fizz")
#     elif num % 5 == 0:
#         print("Buzz")
#     else:
#         print(num)
# #-----------------------------------
# #                          Завдання 2
# number = int(input("Введіть число: "))

# stepenь = int(input("Введіть степінь (від 0 до 7): "))

# if 0 <= stepenь <= 7:
#     result = number ** stepenь  
#     print(number, "у степені", stepenь)
# else:
#     print("Помилка!")
#-----------------------------------
#                           Завдання 3
# vartist_xvulunu = int(input("Введіть вартість розмови за хвилину: "))
# #-----------------------------------
# print("Оберіть, з якого оператора ви телефонуєте:")
# print("1 - Kyivstar")
# print("2 - Vodafone")
# print("3 - Lifecell")
# vid_operatora = int(input("Ваш вибір: "))
# #-----------------------------------
# print("Оберіть, на який оператор ви телефонуєте:")
# print("1 - Kyivstar")
# print("2 - Vodafone")
# print("3 - Lifecell")
# do_operatora = int(input("Ваш вибір: "))
# #-----------------------------------
# if vid_operatora == do_operatora:
#     vartist = vartist_xvulunu * 1.0
# else:
#     vartist = vartist_xvulunu * 1.5

# print("Вартість розмови: ", vartist, "грн за хвилину")
#-----------------------------------
#                           Завдання 4
# prodaza_1 = int(input("Введіть рівень продажів першого менеджера: "))
# prodaza_2 = int(input("Введіть рівень продажів другого менеджера: "))
# prodaza_3 = int(input("Введіть рівень продажів третього менеджера: "))

# if prodaza_1 <= 500:
#     bonus_1 = prodaza_1 * 0.03
# elif prodaza_1 <= 1000:
#     bonus_1 = prodaza_1 * 0.05
# else:
#     bonus_1 = prodaza_1 * 0.08
# salary_1 = 200 + bonus_1
# #-----------------------------------
# if prodaza_2 <= 500:
#     bonus_2 = prodaza_2 * 0.03
# elif prodaza_2 <= 1000:
#     bonus_2 = prodaza_2 * 0.05
# else:
#     bonus_2 = prodaza_2 * 0.08
# prodaza_2 = 200 + bonus_2
# #-----------------------------------
# if prodaza_3 <= 500:
#     bonus_3 = prodaza_3 * 0.03
# elif prodaza_3 <= 1000:
#     bonus_3 = prodaza_3 * 0.05
# else:
#     bonus_3 = prodaza_3 * 0.08
# prodaza_3 = 200 + bonus_3
# #-----------------------------------
# max_prodaza = max(prodaza_1, prodaza_2, prodaza_3)

# if max_prodaza == prodaza_1:
#     prodaza_1 += 200
#     best_manager = "Перший менеджер"
# elif max_prodaza == prodaza_2:
#     prodaza_2 += 200
#     best_manager = "Другий менеджер"
# else:
#     prodaza_3 += 200
#     best_manager = "Третій менеджер"
# #-----------------------------------
# print("\nЗарплата першого менеджера: ", prodaza_1)
# print("Зарплата другого менеджера: ", prodaza_2)
# print("Зарплата третього менеджера: ", prodaza_3)
# print("Кращий менеджер: ", best_manager, "(отримує премію 200$)")
#-----------------------------------
                                # Завдання 1
# num1 = int(input("Введіть число для діапазону:"))
# num2 = int(input("Введіть друге число для діапазону: "))

# summa = 0
# for num in range(num1, num2 + 1):
#     summa += num

# otvet = num2 - num1 + 1
# seredne = summa / otvet

# print("Сума чисел у діапазоні: ", summa)
# print("Середньоарифметичне чисел у діапазоні: ", seredne)
#-----------------------------------
                                # Завдання 2
# num1 = int(input("Введіть число для порахування факторіалу: "))

# factorial = 1
# for i in range(1, num1 + 1):
#         factorial *= i

# print("Факторіал числа ", num1, "дорівнює", factorial)
#-----------------------------------
                                # Завдання 3
# Linia = int(input("Введіть довжину лінії: "))

# print('*' * Linia)
#-----------------------------------
                                # Завдання 4
# linia = int(input("Введіть довжину лінії: "))
# symvol = input("Введіть символ для заповнення: ")

# print(symvol * linia)
#-----------------------------------
# a = int(input("Number1: "))
# b = int(input("Number2: "))
# start = min(a, b)
# end  =  max(a, b)
# start += 0
# end -= 0
# summary = 0
# amount_of_numbers = 0
# current = start
# while current <= end:
#     summary += current
#     amount_of_numbers += 1
#     current += 1
# average = summary / amount_of_numbers
# print("sum = ", summary)
# print("average = ", average)
#-----------------------------------
                                # НОВА ТЕМА LOWER UPPER TITLE CAPITALIZE SWAPCASE
# my_string = "I am a String and I want to be printed"
# print(my_string.lower())#!!! ()) #1 строка всі з маленькой строка - не змінюємій тип даних
# print(my_string.upper())    #2 строка все с великой літери
# print(my_string.title())    #3 строка кожне слово чи буква з заглавной літери
# print(my_string.capitalize()) #4 строка тільки перша літера велика
# print(my_string.swapcase()) #5 розмір великих та маленький дітер змінює значення
#-----------------------------------
                                # ПОШУК str,count(shablon[,startIndex, endIndex])
# my_string = "I am a String and I want to be printed"
# print(my_string.count("a"))
# print(my_string.count("a", 10, 15)) #10 - середній індекс пошук, 15 - кінець пошуку
# print(my_string.count("and")) # тобто скільки слов and зустрічается в my_string 
#-----------------------------------
                                # ПОШУК FIND
# my_string = "I am a String and I want to be printed"
# print(my_string.find("a")) #find - пошук символу, відповідає за пошук в строчці необхідного патерна
# print(my_string.find("A")) #якщо не може знайти, буде повертати значення мінус один
#-----------------------------------
#                                  ПОШУК INDEX
# my_string = "I am a String and I want to be printed"
# print(my_string.index("a")) #index - у разі коли відсутній елемент буду давати помилку
# print(my_string.index("A")) 
#-----------------------------------
#                                  ПОШУК RINDEX
# my_string = "I am a String and I want to be printed"
# print(my_string.rfind("a")) #index - у разі коли відсутній елемент буду давати помилку
# print(my_string.rfind("A")) 

# print(my_string.rindex("a")) #rindex - шукає коли цей елемент зустрічався останній раз, 
# #                           якщо не має то знову буде помилка
#-----------------------------------
#                                  ПОШУК ПЕРЕВІРКИ startswith
# my_string = "I am a String and I want to be printed"
# print(my_string.startswith("I am a")) #startswith - перевіряє чи дійсно воно є в змінной, початок перевіряє
# print(my_string.startswith("i")) #немає
# print(my_string.startswith("w")) #теж немає
#-----------------------------------
#                                  ПОШУК ПЕРЕВІРКИ endswith
# my_string = "I am a String and I want to be printed"
# print(my_string.endswith("printed")) #endswith - з кінця перевіряє чи є воно
# print(my_string.endswith("print"))
#-----------------------------------
#                                  ПОШУК ПЕРЕВІРКИ 
# str_lit = "itstep" #str -  строка с літерами
# str_litnum = "itstep66" #тут літери и цифри
# str_num = "13" #тут тільки цифри
# # lit
# print(str_lit.isalpha()) #isalpha - перевіряє тільки літери
# print(str_litnum.isalpha())
# # lit or num
# print(str_lit.isalnum()) #isalnum - перевіряє з літерами або с числами
# print(str_litnum.isalnum()) #такі дужки ставлять тому що це викликається функція 
# # num
# print(str_lit.isdigit()) #isdigit - перевіряє тільки числа
# print(str_num.isdigit())
#-----------------------------------
#                                  ПОШУК ПЕРЕВІРОК СТРОК
# str_lit = "it step"
# str_title = "Itstep"
# str_biglit = "IT" #говоре що ця строка дійсно велика уся

# print(str_biglit.islower()) #перевіряє чи дійсно всі маленькі
# print(str_lit.islower())

# print(str_biglit.isupper()) #перевіряє чи дійсно всі великі
# print(str_lit.isupper())

# print(str_biglit.istitle()) #перевіряє чи дійсно кожне слово рядко починается с великой літри
# print(str_title.istitle())

# print(str_biglit.isspace()) #перевіряє чи є пробіли в строчці
# print(str_title.istitle())
#-----------------------------------
#                           Модуль 4. Цикли
#                               Завдання 1
# num1 = int(input("Введіть початок діапазону: "))
# num2 = int(input("Введіть кінець діапазону: "))

# for num in range(num1, num2): #цикл перебирає кожне число з діапазону. створює послідовність чисел від num1 до num2
#     if num % 7 == 0: #Оператор if у Python використовується для перевірки умови.
#                      #Оператор if перевіряє, чи число number ділиться на 7 без залишку
#                      #перевіряє, чи число ділиться на 7 без залишку 
#         print(num)
#-----------------------------------
#                               Завдання 2
# num1 = int(input("Введіть початок діапазону: "))
# num2 = int(input("Введіть кінець діапазону: "))

# print("Всі числа діапазону:")
# for number in range(num1, num2):
#     print(number, num2end=' ') #виводить числа в один рядок, розділені пробілом (параметр end=" ").
# print()

# print("Всі числа діапазону в спадному порядку:")
# for number in range(num2, num1 - 1, -1): #створює послідовність чисел у зворотному порядку (крок -1).
#     print(number, num2=' ')
# print()

# print("Числа, кратні 7:")
# for number in range(num1, num2):
#     if number % 7 == 0: #перевіряємо, чи ділиться число на 7 без залишку.
#         print(number, num2=' ')
# print()

# Kilkist_chysel_kratnykh_5 = 0
# for number in range(num1, num2):
#     if number % 5 == 0: #перевіряємо, чи ділиться число на 5 без залишку.
#         Kilkist_chysel_kratnykh_5 += 1

# print("Кількість чисел, кратних 5: ", Kilkist_chysel_kratnykh_5)
#-----------------------------------
#                               Завдання 3
# num1 = int(input("Введіть початок діапазону: ")) #вводяться з клавіатури за допомогою input() і перетворюються на цілі числа за допомогою int().
# num2 = int(input("Введіть кінець діапазону: "))

# for number in range(num1, num2): # цикл перебирає кожне число від num1 до num2 включно.
#     if number % 3 == 0 and number % 5 == 0: #якщо число ділиться без залишку на 3 і на 5, виводиться "Fizz Buzz".
#         print("Fizz Buzz")
#     elif number % 3 == 0: #якщо число ділиться тільки на 3, виводиться "Fizz".
#         print("Fizz")
#     elif number % 5 == 0: #якщо число ділиться тільки на 5, виводиться "Buzz".
#         print("Buzz")
#     else: #якщо число не ділиться ні на 3, ні на 5, виводимо саме це число.
#         print(number)

#if — це оператор, який перевіряє, чи виконується певна умова.
#-----------------------------------
#                            Модуль 4. Цикли
#                            Частина 2
#                            Завдання 1
# num1 = int(input("Введіть початок діапазону: "))
# num2 = int(input("Введіть кінець діапазону: "))

# sum_parn = sum_nepar = sum_kratn = 0  # Суми парних, непарних та чисел, кратних 9
# count_even = count_odd = count_div = 0  # Лічильники кількості таких чисел

# # Цикл для перебору всіх чисел у діапазоні
# for num in range(num1, num2 + 1):
#     if num % 2 == 0:  # Якщо число парне
#         sum_parn += num
#         count_even += 1
#     else:  # Якщо число непарне
#         sum_nepar += num
#         count_odd += 1

#     if num % 9 == 0:  # Якщо число кратне 9
#         sum_kratn += num
#         count_div += 1

# # Обчислення середньоарифметичних
# avg_even = sum_parn / count_even 
# avg_odd = sum_nepar / count_odd
# avg_div = sum_kratn / count_div

# print("Сума парних чисел: ", sum_parn, "середнє арифметичне: ", avg_even)
# print("Сума непарних чисел: ", sum_nepar, "середнє арифметичне: ", avg_odd)
# print("Сума чисел, кратних 9: ", sum_kratn, "середнє арифметичне: ", avg_div)
#-----------------------------------
#                               Завдання 2
# linia = int(input("Введіть довжину лінії: "))
# symvol = input("Введіть символ для заповнення лінії: ")

# for i in range(linia):
#     print(symvol)
#-----------------------------------
#                               Завдання 3
# while True: #створює безкінечний цикл, який триватиме, доки не буде виконана команда break.
#     number = int(input("Введіть число: "))

#     if number > 0:
#         print("Number is positive")
#     elif number < 0:
#         print("Number is negative")
#     elif number == 0:
#         print("Number is equal to zero")

#     if number == 7:
#         print("Good bye!")
#         break
#-----------------------------------
#                               Завдання 4
# summa = 0
# while True:
#     number = int(input("Введіть число: "))

#     if number == 7:
#         print("Good bye!")
#         break

#     summa += number


#     if number > maximum:
#         maximum = number
#     if number < minimum:
#         minimum = number

# print("Сума:", summa)
# print("Максимум:", maximum)
# print("Мінімум:", minimum)
#-----------------------------------
#                           Модуль 4. Цикли
#                           Частина 3
#                           Завдання 1
# number = int(input("Введіть число: "))

# # Виводимо таблицю множення
# for i in range(1, 11): #цикл для ітерацій від 1 до 10
#     result = number * i
#     print(result)
#-----------------------------------
#                           Завдання 3
# a = int(input("Введіть перше число: "))
# b = int(input("Введіть друге число: "))
# while True:
#    c = int(input("Введіть число: "))
#    if c >= a and c <= b:
#        break

#    else:
#        print("Введіть число знову")

# for i in range(a, b + 1): #генерує послідовність чисел від a до b включно.
#    if i == c:
#        print("!", i, "!", sep="", end=" ") # Якщо число i збігається з числом c,
#        # воно виводиться на екран з окликами перед і після нього, 
#        # без пробілів між символами завдяки параметру sep="".
#        #  Параметр end=" " додає пробіл після числа, щоб рядки виводились на одній лінії.
#        #
#    else:
#        print(i, end=" ")
#-----------------------------------
#                           Завдання 4 IMPORT ГРА ВГАДАЙ ЧИСЛО
# import random
# print("Правила гри")
# user_num = None
# count = 0
# rand_num = random.randint(1,1000)
# while user_num != rand_num:
#     print("в тебе залишилось спроб - ", 10 - count)
#     user_num = int(input("print num: "))
#     if user_num == 0:
#         break
#     elif user_num > rand_num:
#         print("рандом менше")
#     elif rand_num > user_num:
#         print("рандом більше")
#     count += 1
#     if count == 10:
#         break
# else:
#     print("ти виграв, витратив спрооб -", count)
# if count == 10 or user_num == 0:
#     print("ти програв або не витримав гри, плакі плакі, число було -", rand_num)
#-----------------------------------
#                                    CENTER
# my_string = "IT STEP P45"
# print(my_string.center(10)) #.center = метод який форматує все по центру
#-----------------------------------
#                                 РЕГУЛЮВАННЯ РОЗМІРІВ ТАБОВ TAB
# my_string = "IT STEP \t\tP45"
# print(my_string.expandtabs(tabsize=4))#tabsize = ... | ... - тут пишеш кількість пробілов, табов
#-----------------------------------
#                                  ljust rjust
# my_string = "IT STEP \t\tP45"
# print(my_string.ljust(20))      #ljust - це форматування для того наш щоб строку вивесте відносно ЛІВОГО краю, виводе на текст з деякі елементи замінюватися і вони додатся,                                
# print(my_string.ljust(20, "@")) #як загальна довжина строки,ширену строки змінює
# print(my_string.ljust(5))

# print(my_string.rjust(20))      #rjust - це форматування для того наш щоб строку вивесте відносно ПРАВОГО краю, виводе на текст з деякі елементи замінюватися і вони додатся,                          
# print(my_string.rjust(20, "@")) #як загальна довжина строки,ширину строки змінює
# print(my_string.rjust(5))
#-----------------------------------
# my_string = "IT STEP \t\tP45"
# print(my_string.rjust(20))                   
# print(my_string.rjust(20, "@")) 
# print(my_string.rjust(5))
# print(my_string[0:5])
#-----------------------------------
#                                  BACKSLASH
# my_str = "write \" "
# print(my_str)
#-----------------------------------
#                                  
# normal_str = "thi is a \nnormal string"
# print(normal_str)

# raw_str = r"this is a \n raw string"
# print(raw_str)
#-----------------------------------
# errraw1 = r'\ '
# errraw2 = r'123'
# errraw3 = r'abc\\\ '
# print(errraw1)
# print(errraw2)
# print(errraw3)
#-----------------------------------
#                                   FORMAT
# userlog = input("print name: ")
# strform = "welcome {}. lets start game ! You {}". format(666, userlog)
# print(strform)
#-----------------------------------
#                       Модуль 4. Цикли
#                       Частина 3  
#                       Завдання 1
# x = int(input("Введіть число x: "))
# y = int(input("Введіть число y: "))

# result = x ** y

# print(x, "у степені", y, "дорівнює", result)
#-----------------------------------
#                       Завдання 2
# answer = 0
# for i in range(100, 1000):
#     a, b, c = str(i) # Перетворюємо число i на рядок та присвоюємо цифри змінним a, b, c
#     if a==b or a==c or b==c: # Перевірка, чи є дві однакові цифри
#         answer += 1

# print(answer)
#-----------------------------------
#                       Завдання 3
# count1=0
# count2=0
# for a in range(100,9999):
#     n1=(a//1000)
#     n2=(a//100)%10
#     n3=(a%10)//10
#     n4=a%10
#     if a <=1000:
#         (n2!=n3 or n2!=n4 or n3!=n4)
#         count1 += 1
#     if a >=1000:
#         (n1!=n2 or n1!=n3 or n1!=n4 or n2!=n3 or n2!=n4 or n3!=n4)
#         count2 += 1
# print("Количество разных целых чисел в диапазоне от 100 до 9999:",count1+count2 )
#-----------------------------------
#                       Завдання 4
# number = input("Введіть будь-яке ціле число: ")

# #створюємо порожній рядок для збереження результату
# result = ""

# #проходимо через кожну цифру у введеному числі
# for digit in number:
#     #якщо цифра не '3' і не '6', додаємо її до результату
#     if digit != '3' and digit != '6':
#         result += digit
        
# print("Число без цифр 3 і 6:", result)
#-----------------------------------
#                       ФОРМУТУВАННЯ
# formatstr = "my name is {} im {}".format(99, "Artem")
# print(formatstr) 
# # спочатку перші {} потім другі {}
#-----------------------------------
# formatstr = "my name is {name} im {age}".format(age = 99, name = "Artem")
# print(formatstr) 
# #тобто спочатку іде нейм бо його визвали в скобках а потім вже ейдж
#-----------------------------------
# age = 99
# name = "Artem"
# formatstr = "my name is {name} im {age}".format(name = name, age = age)
# print(formatstr) 
#-----------------------------------
# newstr = "your salary is {0:9.2f}".format(200.286)
# print(newstr)
# 0 = нулевій елеамент
# 9 = від правого края числа до застосовоного крапки форматування 9 символів буде використованно 
# 2 = скільки чисел треба вивестаи після коми
# f = дробове число буде дійсне
#-----------------------------------
# usernum = int(input("your num?"))
# mystrb = "the binary num = {n} is 5= {n:b}".format(n = usernum)
# print(mystrb)
#n:b - виводе число в бінарний формат, тобто переводится в значення дві кола нулі та одиниці 
#-----------------------------------
# usernum = int(input("your num?"))
# mystrb = "the binary num = {n} is = {n:b}".format(n = usernum)
# print(mystrb)
# mystrh = "the hexdecimal num = {n} is = {n:x}".format(n = usernum)
# print(mystrh)
#при виведенні буде ff - це як одне число
#-----------------------------------
# usernum = int(input("your num? "))
# mystrb = "the binary num = {n} is = {n:b}".format(n = usernum)
# print(mystrb)
# mystrh = "the hexdecimal num = {n} is = {n:x}".format(n = usernum)
# print(mystrh)
# mystrd = "the decimal num = {n} is = {n:d}".format(n = usernum)
# print(mystrh)
# mystro = "the octal num = {n} is = {n:o}".format(n = usernum)
# print(mystro)
# mystrc = "the char num = {n} is = {n:c}".format(n = usernum)
# print(mystrc)
#виводе в двійковому на вісівковому значенні
#octal - вісівкоме формат чисел
#char - ASCII кожному числу відповідає своя буква, є спеціальній алфавіт таблиця
#-----------------------------------
# mystrp = "you have {:<10} points"
# print(mystrp.format(12))
#-----------------------------------
# mystrp = "you have {:<10} points" # < - зліва буде
# print(mystrp.format(12))
# mystrp = "you have {:>10} points" # >  - справа буде
# print(mystrp.format(12))
# mystrp = "you have {:^10} points" # ^ -  по середині
# print(mystrp.format(12))
#-----------------------------------
# mystr1 = "number is {:<10.2f}!"
# print(mystr1.format(34.13413))
# mystr1 = "number is {:>10.2f}!"
# print(mystr1.format(34.13413))
# mystr1 = "number is {:^10.2f}!"
# print(mystr1.format(34.13613)) #якщо в дробовій частині більше 5, то число зліва округлится до більшого числа
#-----------------------------------
#                           МЕТОД STRING
# import string
# mystr_digits = string.digits
# print(mystr_digits)
#-----------------------------------
# import string
# print(string.digits)
# print(string.ascii_letters)
# print(string.ascii_lowercase)
# print(string.ascii_uppercase)
# print(string.punctuation)
# print(string.printable) #все разом виводится також и TAB
#-----------------------------------
# import string #визиває бібліотеку
# import random
# userlogin = "".join(random.sample((string.ascii_lowercase), 6))  #за скобками ввели стільки скільки символів буде в userlogin #дозволяє вибрати один випадковий елемент із переліку і ми можемо обрати який саме
# userpass = "".join(random.sample((string.ascii_letters+string.digits), 8)) #за скобками ввели стільки скільки символів буде в userpass, ввели скільки повинно бути символів для sample ха скобками
# print("login = ", userlogin)
# print("password = ", userpass)
#-----------------------------------
#                               Модуль 4. Цикли
#                               Частина 5
#                               Завдання 1
# Введення числа
# number = int(input("Введіть число: "))

# while True:
#     print("\nМеню:")
#     print("1. Порахувати кількість цифр у числі")
#     print("2. Порахувати суму цифр")
#     print("3. Обчислити середнє арифметичне цифр")
#     print("4. Порахувати кількість нулів у числі")
#     print("5. Вихід")
    
#     choice = input("Оберіть дію (1-5): ")

#     if choice == "1":
#         # Підрахунок кількості цифр у числі
#         count_digits = len(str(number))
#         print(f"Кількість цифр у числі: {count_digits}")
    
#     elif choice == "2":
#         # Обчислення суми цифр
#         sum_digits = sum(int(digit) for digit in str(number))
#         print(f"Сума цифр: {sum_digits}")
    
#     elif choice == "3":
#         # Обчислення середнього арифметичного цифр
#         count_digits = len(str(number))
#         sum_digits = sum(int(digit) for digit in str(number))
#         average_digits = sum_digits / count_digits
#         print(f"Середнє арифметичне цифр: {average_digits:.2f}")
    
#     elif choice == "4":
#         # Підрахунок кількості нулів у числі
#         count_zeros = str(number).count('0')
#         print(f"Кількість нулів у числі: {count_zeros}")
    
#     elif choice == "5":
#         print("Завершення програми.")
#         break
    
#     else:
#         print("Невірний вибір. Спробуйте ще раз.")
#-----------------------------------
#                               Завдання 2
# size = int(input("Введіть розмір клітинки: "))

# board_size = 8  #cтандартна шахова дошка 8x8

# for row in range(board_size): #відповідає за кількість рядків на шаховій дошці.
#     for i in range(size): #дублює рядок клітинок відповідно до розміру
#         line = ""
#         for col in range(board_size):
#             #вибір малюнка для кожної клітинки
#             if (row + col) % 2 == 0:
#                 line += "*" * size  #клітинка чорного кольору
#             else:
#                 line += "-" * size  #клітинка білого кольору
#         print(line)
#-----------------------------------
#                               Завдання 3
# size = int(input("Введіть розмір ромба: "))

# for i in range(size):
#     print(" " * (size - i - 1) + "*" * (2 * i + 1)) #додає відповідну кількість пробілів, щоб вирівняти зірочки. додає потрібну кількість зірочок у кожному рядку

# for i in range(size - 2, -1, -1): #-1  поступово зменшує кількість зірочок у кожному рядку
#     print(" " * (size - i - 1) + "*" * (2 * i + 1)) #формують нижню половину ромба
#-----------------------------------
# abs - модуль числа
#-----------------------------------
#                               Завдання 3
# import random

# print("level 1-e 2-m 3-h")
# level = int(input("print lvl: "))

# if level == 1:
#     max_num = 10
#     max_que = 3
# elif level == 2:
#     max_num == 100
#     max_que = 6
# elif level == 3:
#     max_num = 1000
#     max_que = 9
# else:
#     print("errr")

# user_correct = 0

# for i in range(max_que):
#     num1 = random.randint(1, max_num)
#     num2 = random.randint(1, max_num)
#     correct_dob = num1 * num2
#     user_answer = int(input("How result {0} * {1}?".format(num1, num2)))
#     if user_answer == correct_dob:
#         print("+")
#         user_correct += 1
#     else:
#         print("plaki plaki result = ", correct_dob)

# score = (user_correct/max_que) * 100
# print("you have correct answer % = ", score)
#-----------------------------------
# size = int(input("Print size: "))
# print("$  " * size)
# for i in range(size-2): # пробілів потрібно загальна кількість розмірів -2 значка
#     print("$  " + "  "* (size-2) +  "$")
# print("$  " * size)
#-----------------------------------
# size = int(input("Print size: "))
# print("$  " * size)
# for i in range(size):
#     if i == 0 or i == size -1:
#         print("$  "* size)
#     else:
#         print("$  " * size)
#-----------------------------------
# size = int(input("Print size: "))
# for i in range(size):
#     if i == size - 1:
#         print("*" * (2 * size-1))
#     else:
#         spaces_out = " " * (size - i-1) 
#         spaces_in = " " * (2 * i-1) 
#         if i == 0:
#             print(spaces_out + "*")
#         else:
#             print(spaces_out + "*" + spaces_in + "*")
#-----------------------------------
#запитуємо користувача вибір фігури та розмір
# print("Оберіть фігуру для відображення:")
# print("a - Лівий верхній трикутник")
# print("b - Правий верхній трикутник")
# print("v - Нижній трикутник")
# print("g - Верхній трикутник")
# print("d - Діамант по центру")
# print("e - Діагональні хрести")
# print("zh - Лівий нижній трикутник")
# print("z - Правий нижній трикутник")
# print("i - Великий діагональний трикутник зліва")
# print("k - Верхній правий діагональний трикутник")

# choice = input("Введіть букву фігури: ")
# n = int(input("Введіть розмір фігури: "))

# #виводимо фігуру на основі вибору користувача
# if choice == "a":
#     #лівий верхній трикутник (фігура "а")
#     for i in range(n):
#         for j in range(n):
#             if j <= i:
#                 print("*", end="")
#             else:
#                 print(" ", end="")
#         print()

# elif choice == "b":
#     #правий верхній трикутник (фігура "б")
#     for i in range(n):
#         for j in range(n):
#             if j >= n - i - 1:
#                 print("*", end="")
#             else:
#                 print(" ", end="")
#         print()

# elif choice == "v":
#     #нижній трикутник (фігура "в")
#     for i in range(n):
#         for j in range(n):
#             if j >= i:
#                 print("*", end="")
#             else:
#                 print(" ", end="")
#         print()

# elif choice == "g":
#     # Верхній трикутник (фігура "г")
#     for i in range(n):
#         for j in range(n):
#             if i <= j:
#                 print("*", end="")
#             else:
#                 print(" ", end="")
#         print()

# elif choice == "d":
#     #діамант по центру (фігура "д")
#     for i in range(n):
#         for j in range(n):
#             if abs(i - n // 2) + abs(j - n // 2) <= n // 2:
#                 print("*", end="")
#             else:
#                 print(" ", end="")
#         print()

# elif choice == "e":
#     #діагональні хрести (фігура "е")
#     for i in range(n):
#         for j in range(n):
#             if i == j or i + j == n - 1:
#                 print("*", end="")
#             else:
#                 print(" ", end="")
#         print()

# elif choice == "zh":
#     #лівий нижній трикутник (фігура "ж")
#     for i in range(n):
#         for j in range(n):
#             if j <= n - i - 1:
#                 print("*", end="")
#             else:
#                 print(" ", end="")
#         print()

# elif choice == "z":
#     #правий нижній трикутник (фігура "з")
#     for i in range(n):
#         for j in range(n):
#             if j >= i:
#                 print("*", end="")
#             else:
#                 print(" ", end="")
#         print()

# elif choice == "i":
#     #великий діагональний трикутник зліва (фігура "і")
#     for i in range(n):
#         for j in range(n):
#             if i >= j:
#                 print("*", end="")
#             else:
#                 print(" ", end="")
#         print()

# elif choice == "k":
#     #верхній правий діагональний трикутник (фігура "к")
#     for i in range(n):
#         for j in range(n):
#             if i + j >= n - 1:
#                 print("*", end="")
#             else:
#                 print(" ", end="")
#         print()

# else:
#     print("Неправильний вибір")
#-----------------------------------
#                                    ГЕНЕРАТОР СПИСКІВ
# list3 = [i+"*" for i in "itstep"]
# print(list3)
# list4 = [i*5 for i in "itstep"]
# print(list4)
#-----------------------------------
# list4 = [i*i for i in range(1, 100) if i % 2 == 0] #i*i - те що додасься до списку якщо i = 2, 
# print(list4) #квадрати парних чисел виводимо
#-----------------------------------
# student = ["Ivan", "Denis", "Artem", "Max", "Aleks"]
# newstudent = [i for i in student if i!= "Ivan" and i!= "Artem"] #ті імена які ми не писали, тепер йх нема в консолі в списку
# print(newstudent)
#-----------------------------------
#                                    З КІЛЬКОМА СПИСКАМИ
# list7 = [x*y for x in range(1,11) for y in range(1,11)] #for перебирає всі значення, поки цикл не дійде до кінця тобто x, y берется з іншого циклу, змінуюємо значення и знову перебираємо
# print(list7)
#-----------------------------------
#                                    ІНДЕКСАЦІЯ СПИСКІВ, ЗБЕІГАННЯ СПИСКІВ
#Зберігання начинается з 0
#len = перевіряє довжину списку
#-----------------------------------
# mylist = ["itstep",1,2,3,4,5,6,"hp", ["iphone", "nokia",[3222, "asus"]]] #в списках інші списки, використовується як числа символи і тд, 
# print(mylist[7])
# print(mylist[7][1])
# print(mylist[7][2])
# print(mylist[7][2][1])
# print(mylist[7][2][1][1])
#-----------------------------------
#                                    ЗРІЗ
# ЗРІЗ в списку - це виводится певний діапазон елементів
# Наприклад
# mylist = ["itstep",1,2,3,4,5,6,"hp", ["iphone", "nokia",[3222, "asus"]]]
# print(mylist[1:4])  
# print(mylist[0:7])  
# print(mylist[0:7:2])  
# print(mylist[::-1])#перевертає список
# print(mylist[-3::-1])#починается з -3 елементи и також далі перевернутий список
#-----------------------------------
#                                    ОСНОВНІ ПОНЯТТЯ
# numlist = [1,2,6,2,1,6,8,56,234,1,56,326,23,7]
# print(len(numlist))#увесь список перераховує
# print(sorted(numlist))#вивід сортованого списку правильно
# print(numlist) #виводе список після сортування
# print(sum(numlist))#сума списку
# print(min(numlist))#мінімум списку
# print(max(numlist))#максимум списку
#індексація починаеться з 0 а кількість з 1
# numlist = [1,2,6,2,1,6,8,56,234,1,56,326,23,7]
# numlist2 = [13,2,[23]]
# numlist3 = numlist + numlist2
# print(numlist3)
# print(numlist2*5)
#-----------------------------------
#                                       МЕТОДИ СПИСКУ
# numlist = [1,2,6,2,1,6,8,56,234,1,56,326,23,7]
# for num in range(len(numlist)):
#     print(numlist[num]) #в рядок їдуть всі числа
#-----------------------------------
# append = додати будь що до списку
#-----------------------------------
# numlist = [1,2,6,2,1,6,8,56,234,1,56,326,23,7]
# numlist.append(777)
# print(numlist)
# for i in range(5):
#     numlist.append(input("print num"))
# print(numlist)
#-----------------------------------
# numlist = [1,2,6,2,1,6,8,56,234,1,56,326,23,7]
# numlist.append(777)
# print(numlist)
# for i in range(5):
#     numlist.append(input("Print num: "))
# print(numlist)
# numlist.insert(1, "brawlstars") #insert - ми вказуємо що хочемо поставити на 1 місце, 1 з початку це індекс
# print(numlist)
#-----------------------------------
#                                    ЗАБРАТИ ШОСЬ З СПИСКУ, REMOVE, POP
# numlist = [1,2,6,2,1,6,8,56,234,1,56,326,23,7]    
# numlist.remove(234) #тобто забрали з списку 234, і так далі
# print(numlist)            
#-----------------------------------
# numlist = [1,2,6,2,1,6,8,56,234,1,56,326,23,7]    
# numlist.remove(234) 
# print(numlist) 
# numlist.pop(2) #pop - ще і забирає індекс в придачу
# print(numlist) 
#-----------------------------------
#pop - вилучає певний індекс, якщо не вказувати індекс, буде вилучати останній елемент який був
#-----------------------------------
#                                    CLEAR
# numlist = [1,2,6,2,1,6,8,56,234,1,56,326,23,7]    
# numlist.remove(234) 
# print(numlist) 
# numlist.pop(2)
# print(numlist)      
# numlist.pop()
# print(numlist)     
# numlist.clear() #clear - очищає увесь список
# print(numlist)                       
#-----------------------------------
#                                    ПОШУК
# numlist = [1,2,6,2,1,6,8,56,234,1,56,326,23,7]   
# print(numlist.index(234))
# print(numlist.count(2)) #рахує кільккість входженнь елемента в список
#-----------------------------------
#                                    SORT
# numlist = [1,2,6,2,1,6,8,56,234,1,56,326,23,7]
# print(numlist.index(234))
# print(numlist.count(2))
# numlist.sort() #просортурувало в правильному порядку
# print(numlist)
# numlist.sort(reverse=True) #переверне список в обратному порядку, True = для того щоб перевертання надали статус true, дозволяємо
# print(numlist)
#-----------------------------------
# import random
# nums = [random.randint(-1000, 1000) for i in range(10)]#Генерується список з 10 випадкових цілих чисел в діапазоні від -1000 до 1000.
# print(nums)

# #сума від'ємних чисел
# sum_vid = 0
# for num in nums: # перевіряє кожне число в списку і додає його воно від'ємне
#    if num < 0:
#        sum_vid += num
# print('sum_vid = ', sum_vid)

# #сума парних чисел
# sum_parn = 0
# for num in nums:
#    if num % 2 == 0: #перевіряє чи цисло парне
#        sum_parn += num
# print('sum_parn =', sum_parn)

# #сума непарних чисел
# sum_nepar = 0
# for num in nums:
#    if num % 2 != 0: #перевіряє чи цисло непарне
#        sum_nepar += num
# print('sum_nepar =', sum_nepar)

# #добуток елементів з індексами, кратними 3
# dobutok_3 = 1
# for i in range(len(nums)):
#     if i % 3 == 0:
#         dobutok_3 *= nums[i]
# print('dobutok_3 =', dobutok_3)


# #добуток елементів між мінімальним та максимальним елементом
# dobutok_min_max = 1
# min_num = min(nums)
# max_num = max(nums)
# for num in nums:
#    if num > min_num and num < max_num:
#        dobutok_min_max *= num

# print('dobutok_min_max =', dobutok_min_max)
#-----------------------------------
# import random
# rannum = [random.randint(-1000, 1000) for i in range (10)]
# numdod = [i for i in rannum if i < 0]
# print(sum(numdod))
# numpar = [i for i in rannum if i % 2 == 0]
# print(sum(numpar))
# numnpar = [i for i in rannum if i % 2 != 0]
# print(sum(numnpar))
#-----------------------------------
#                                   ДЗ:
#                            Модуль 5. Рядки. Списки
#                                  Частина 1
#                                  Завдання 1
# input_ryadok = input("Введіть рядок: ")

# normalno_ryadok = ""

# # Перебираємо кожен символ у введеному рядку
# for char in input_ryadok:
#     if char.isalnum(): #char - ASCII кожному числу відповідає своя буква, є спеціальній алфавіт таблиця
#         #isalnum - перевіряє з літерами або с числами
#         normalno_ryadok += char.lower()

# # Перевіряємо, чи є рядок паліндромом
# if normalno_ryadok == normalno_ryadok[::-1]:
#     print("Цей рядок є паліндромом.")
# else:
#     print("Цей рядок не є паліндромом.")
#-----------------------------------
#                                   Завдання 2
# # Введення тексту від користувача
# text = input("Введіть текст: ")

# # Введення списку зарезервованих слів, розділених комами
# reserved_words = input("Введіть список зарезервованих слів (через кому): ").split(',')

# # Очищення зарезервованих слів: видаляємо зайві пробіли та приводимо до нижнього регістру
# reserved_words = [word.strip().lower() for word in reserved_words]

# # Розбиваємо текст на слова
# words = text.split()

# # Змінюємо регістр зарезервованих слів у тексті
# for i in range(len(words)):
#     # Видаляємо розділові знаки для порівняння
#     clean_word = ''.join(filter(str.isalnum, words[i])).lower()
#     if clean_word in reserved_words:
#         words[i] = words[i].upper()

# # Об'єднуємо слова назад у текст
# modified_text = ' '.join(words)

# # Виводимо змінений текст
# print("Змінений текст:", modified_text)
#-----------------------------------
#                                   Завдання 3
# text = input("Введіть текст: ")

# #речення закінчуються символами ".", "!", "?"
# sentence_endings = {'.', '!', '?'}

# #підрахунок кількості речень
# sentence_count = sum(for char in text if char in sentence_endings)

# print("Кількість речень у тексті:", sentence_count)
#-----------------------------------
#                                    НОВЕ ДЗ:
#                                    ЗАВДАННЯ 1:
# #1
# import random
# list_num1 = [random.randint(-1000, 1000) for i in range(100)]
# list_num2 = [random.randint(-1000, 1000) for i in range(100)]
# list_num_3 = list_num1+list_num2
# print(list_num_3)
# #2  
# unique_list = []
# for i in list_num_3:
#     if i not in unique_list:
#         unique_list.append(i)
# print(unique_list)
# #3
# common_elements = []
# for i in list_num1:
#     if i in list_num2 and i not in common_elements:
#         common_elements.append(i)
# print(common_elements)
# #4
# unique_elements = []
# for i in list_num1:
#     if i not i n list_num2:
#         unique_elements.append(i)
# for i in list_num2:
#     if i not i n list_num1:
#         unique_elements.append(i)
# print(unique_elements)
# #5
# minmax = [min(list_num1), max(list_num1), min(list_num2), max(list_num2)]
# print(minmax)
#-----------------------------------
#                                    ФУНКЦІЇ V2
# print()
# len()
# list()
# int()
# float()
# bool()
# input()
# str()
# round()
# abs()
# min()
# max()
# format()
# range()
# sum()
# type()
# print(type("hello world"))
# open()
#-----------------------------------
#                                   ОКРУГЛЕННЯ MATH
# import math
# x = 0.24
# y = 0.87
# q = 2
# #up
# print(math.ceil(x))
# print(math.ceil(y))
# print(math.ceil(q))
# #down
# print(math.floor(x))
# print(math.floor(y))
# print(math.floor(q))
#-----------------------------------
# import math
# x = -2.45
# y = 1.5
# print(math.modf(x))
# print(math.modf(y))

# print(math.trunc(x))
# print(math.trunc(y))
#-----------------------------------
# import math
# x = -2.45
# y = 1.5
# q = 4

# print(abs(x))
# print(abs(y))
# print(abs(q)) #abs - модуль числа завжди буде позитивним

# print(math.fabs(x))
# print(math.fabs(y))
# print(math.fabs(q))

# print(math.pi) #обчислення круга кола і тд...
#-----------------------------------
#                                    IMPORT RANDOM
# import random
# for i in range(3):# рази повторити
#     print("step = ", i+1)
#     print(random.randint(1,5)) #randint[1,5], цу функція яка створює рандомні числа, спочатку менше вводимо а потім більше число, наприклад (-6;-10) це буде помилка, -10 менше за -6 і воно стоіть попереду -6
#     print(random.randint(-3,5))
#     print(random.randint(-10,-6))
#-----------------------------------
#                                    RANDRANGE
# import random
# for i in range(3):
#     print("step = ", i+1)
#     print(random.rangrange(10)) # [0, 40]
#     print(random.rangrange(-4, 3)) # [-4, 3]
#     print(random.rangrange(10,20,3)) # [10,20,3] | №10,13,16,19 | #3 - задаєтся крок або step, тобто на 3 кроки пересуваємося
#-----------------------------------
#                                    ПСЕВДОРАНДОМ
# import random
# random.seed(52)
# for i in range(3):
#     print("step = ", i+1)
#     print(random.random())
#-----------------------------------
# import random
# student = ["Denys", "Mark", "Arseniy", "Yurii"]
# grade = [6,8,10,12]
# for i in range(4):
#     print(random.choice(student), end = " ")
#     print(random.choice(grade))
#-----------------------------------
#                                    Модуль 5. Рядки. Списки
#                                        Частина 3
#                                        Завдання 2
# import random

# size = int(input("Введіть кількість елементів у списку: "))
# num = [random.randint(-1000, 1000) for i in range(size)]

# print("Початковий список: ", num)

# #перебирає кожен елемент num зі списку num
# #перебір усіх чисел у num
# parni_num = [num for num in num if num % 2 == 0]
# neparni_num = [num for num in num if num % 2 != 0]
# vidmne_num = [num for num in num if num < 0]
# dodatne_num = [num for num in num if num > 0]

# #заміна елементів кратних 5 на їхні квадрати
# kratne5_num = [num ** 2 if num % 5 == 0 else num for num in num]

# print("Парні числа:", parni_num)
# print("Непарні числа:", neparni_num)
# print("Від'ємні числа:", vidmne_num)
# print("Додатні числа:", dodatne_num)
# print("Кратне 5 числа:", kratne5_num)
#-----------------------------------
#                                    ЕЛЕМЕНТИ ФУНКЦІЇ, DEF
# def імя_функціїї(вхідніпараметри): #  - ключове слово, не функція!!!
#      тіло функції
#       pass #пустота
#-----------------------------------
# def printMsg():
#     print("Hello World")

# printMsg() #обовязково писато бо не заробе функція, тобто ми її викликали        
# print("bye")
#-----------------------------------
# printMsg()   
# print("bye")

# def printMsg():
#     print("Hello World") #тут вже помилка, так працювати не буде
#-----------------------------------
#                                    ПАРАМЕТРИ ФУНКЦІЇ, ТОБТО ЩО В ДУЖКАХ
# def printMsg(word1, word2): #в дужках параметри функції
#     print(word1)            #тіла функції
#     print(word2)

# word1 = "Hello World"       #частини коду не в функції 
# word2 = "hello to you"

# printMsg(word1, word2)#функція(парам1, парам2), це вже важаєтся як аргумент функції, не параметри! тут й викливаєтся функція 
#-----------------------------------
# a = input("put equasion: ")
# b = 0
# for char in a:
#     if char in '+=*/':
#         c = char
#         break
#     b += 1
# num1 = int(a[:b])
# num2 = int(a[-1:b])
# print(num1)
# print(num2)
#-----------------------------------
#                                ВИКЛИКИ ФУНКЦІЇ
# def calculate (a, b, c):
#     print(a+b*c**2)

# x = 5
# y = 7
# q = 9

# calculate(x,y,q)
# calculate(x,y,10)
# calculate(x,int(input("Print num: ")), 10)
# calculate(1,2,10)
# calculate(1,2, c = 5)
#----------------------------------
#                                RETURN
# def modname (username):
#     newname = username.upper()
#     return newname #викликає та повертає функцію
#     print("bye")

# name = input("Print name: ")
# print(modname(name))
#-----------------------------------
# def calculate(a,b):
#     return a+b

# x = float(input("Input x: "))
# c = float(input("Input y: "))

# if calculate(x,c) <= 0:
#     y = 5*x+2*c
# else:
#     y = 10*x-3*c

#     print("y = ", y)
#-----------------------------------
# def modname (username):
#     newname = username.upper()
#     newname2 = username.lower()
#     return newname, newname2

# name = input("Print name: ")
# print(modname(name))                       
#-----------------------------------
# def checklog(userlog):
#     if userlog == "admin":
#         return userlog.upper()
#     elif userlog == "user":
#         return userlog.lower()
#     else:
#         return "wrong login"
    
# print(checklog(input("Print login: ")))
#-----------------------------------
# import random

# def back():
#     newlist = [random.randint(-1000, 1000) for i in range (1,101)]
#     coolist = sorted(newlist)
#     return coolist[-2]

# coolnum = back()
# print("Другий по величині елeмент = ", coolnum)
#-----------------------------------
#                                    Модуль 6. Функції
#                                        Частина 1
#                                       Завдання 1
# def display_text():
#     print('"Don\'t let the noise of others\' opinions')
#     print('drown out your own inner voice."')
#     print('Steve Jobs')

# display_text()
#-----------------------------------
#                                       Завдання 2
# def display_odd_numbers(start, end): #star, end - межі діапазону
#     for number in range(start + 1, end): #перебор чисел між start та end.
#         if number % 2 != 0:
#             print(number)

# display_odd_numbers(3, 10)# 3 - початок діапазону, 10 - кінець
#-----------------------------------
#                                       Завдання 3
# def draw_line(length, napryamok, symvol):
#     if napryamok == 'horizontal':
#         print(symvol * length)
#     elif napryamok == 'vertical':
#         for i in range(length):
#             print(symvol)
#     else:
#         print("Wrong napryamok! Use 'horizontal' or 'vertical'.")


# draw_line(5, 'horizontal', '*')
# draw_line(3, 'vertical', '#')
#-----------------------------------
#                                       Завдання 4
# def max_four(a, b, c, d):
#     return max(a, b, c, d)

# four_num = max(2, 13, 7, 6)
# print("Максимальне число:", four_num)
#-----------------------------------
#                                       Завдання 5
# def sum_in_diapazon(start, end):
#     return sum(range(start, end))

# print("Сума чисел у діапазоні:", sum_in_diapazon(1, 5))
#-----------------------------------
#                                       Завдання 6
# def proste(n):
#     #просте число повинно бути більше 1
#     if n <= 1:
#         return False

#     #перевірка на ділення числа від 2 до кореня з n
#     for i in range(2, int(n**0.5) + 1):
#         if n % i == 0:
#             return False

#     return True

# print(proste(11))  # True, бо 11 просте число
# print(proste(10))  # False, бо 10 не просте
#-----------------------------------
#                                       Завдання 7
# def is_lucky_number(n):
#     # Перевірка, чи є число шестизначним
#     if n < 100000 or n > 999999:
#         return False

#     # Перетворюємо число в рядок для доступу до кожної цифри
#     n_str = str(n)

#     # Обчислюємо суму перших трьох цифр і останніх трьох цифр
#     first_half_sum = int(n_str[0]) + int(n_str[1]) + int(n_str[2])
#     second_half_sum = int(n_str[3]) + int(n_str[4]) + int(n_str[5])

#     # Порівнюємо суми
#     return first_half_sum == second_half_sum

# # Приклад виклику функції
# print(is_lucky_number(123420))  # True, число щасливе
# print(is_lucky_number(723422))  # False, число нещасливе
#-----------------------------------
#                                    Модуль 5. Рядки. Списки
#                                            Частина 3
#                                           Завдання
# import random

# list1 = [random.randint(1, 100) for i in range(10)]
# list2 = [random.randint(1, 100) for i in range(10)]

# print("Список 1:", list1)
# print("Список 2:", list2)

# # 1. Сформувати третій список, що містить елементи обох списків
# merged_list = list1 + list2
# print("Об'єднаний список:", merged_list)

# # 2. Сформувати третій список, що містить елементи обох списків без повторів
# merged_list_unique = []
# for item in merged_list:
#     if item not in merged_list_unique:
#         merged_list_unique.append(item)
# print("Об'єднаний список без повторів:", merged_list_unique)

# # 3. Сформувати третій список, що містить елементи спільні для двох списків
# common_elements = []
# for item in list1:
#     if item in list2 and item not in common_elements:
#         common_elements.append(item)
# print("Спільні елементи:", common_elements)

# # 4. Сформувати третій список, що містить тільки унікальні елементи кожного зі списків
# unique_elements = []
# for item in list1:
#     if item not in list2 and item not in unique_elements:
#         unique_elements.append(item)
# for item in list2:
#     if item not in list1 and item not in unique_elements:
#         unique_elements.append(item)
# print("Унікальні елементи:", unique_elements)

# # 5. Сформувати третій список, що містить тільки мінімальне та максимальне значення кожного зі списків
# min_max_elements = [min(list1), max(list1), min(list2), max(list2)]
# print("Мінімальні та максимальні значення кожного списку:", min_max_elements)
#-----------------------------------
#                                    Модуль 5. Рядки. Списки
#                                         Частина 2
#                                        Завдання 1
# vuraz = input("Введіть арифметичний вираз: ")

# # Знаходимо операцію в виразі
# if "+" in vuraz:
#     num1, num2 = vuraz.split("+")
#     result = float(num1) + float(num2)
# elif "-" in vuraz:
#     num1, num2 = vuraz.split("-")
#     result = float(num1) - float(num2)
# elif "*" in vuraz:
#     num1, num2 = vuraz.split("*")
#     result = float(num1) * float(num2)
# elif "/" in vuraz:
#     num1, num2 = vuraz.split("/")
#     result = float(num1) / float(num2)

# # Виводимо результат
# print("Результат виразу:", result)
#-----------------------------------
#                                        Завдання 2
# import random

# numbers = [random.randint(-10, 10) for i in range(10)]

# print("Список чисел:", numbers)

# min_value = min(numbers)
# max_value = max(numbers)

# #лічильники для від'ємних, додатних чисел і нулів
# negative_count = 0
# positive_count = 0
# zero_count = 0

# #перевіряємо кожен елемент списку
# for num in numbers:
#     if num < 0:
#         negative_count += 1
#     elif num > 0:
#         positive_count += 1
#     else:
#         zero_count += 1

# print("Мінімальний елемент:", min_value)В
# print("Максимальний елемент:", max_value)
# print("Кількість від'ємних елементів:", negative_count)
# print("Кількість додатних елементів:", positive_count)
# print("Кількість нулів:", zero_count)
#-----------------------------------
# import math
# listnum = [i for i in range(1, 101)] #список чисел від 1 до 100.

# def is_prime(num):
#     if num == 1:
#         return True
#     list_count = []    
#     for i in range(2, int(math.sqrt(num))+1): #aqrt -  обчислення квадратного кореня 
#         if num % i == 0:
#             list_count.append(num)
#     if len(list_count) < 1: #перевір
#         return True

# list_num_prime = []

# def list_prime(listnum):
#     for i in listnum:   
#         if is_prime(i):
#             list_num_prime.append(i)

# list_prime(listnum)
# print(list_num_prime)
# print(len(list_num_prime))
#-----------------------------------
#                                        Завдання 1
# import math
# listnum = [i for i in range(1, 101)] 

# def is_prime(num):
#     if num <= 1: #якщо число менше або дорівнює 1, воно не є простим, тому функція повертає False
#         return False
#     for i in range(2, int(math.sqrt(num)) + 1): #перебираємо числа від 2 до квадратного кореня числа num. Якщо num ділиться на будь-яке з цих чисел без залишку, воно не є простим, і функція повертає False.
#         if num % i == 0:
#             return False
#     return True

# list_num_prime= [is_prime(i) for i in listnum] #використовуємо генератор списків для створення нового списку, де кожне число з listnum замінено на True, якщо воно є простим, і False в іншому випадку.

# print(list_num_prime)
#-----------------------------------
#                                        Завдання 2
# # Функція для перевірки, чи є число простим
# def is_prime(num):
#     if num <= 1:  # Перевіряємо, чи число менше або дорівнює 1
#         return False  # Число 1 і всі менші за нього не є простими
#     for i in range(2, num):  # Перебираємо всі числа від 2 до (num - 1)
#         if num % i == 0:  # Якщо num ділиться без залишку на i
#             return False  # Це число не є простим
#     return True  # Якщо не знайшли дільників, число є простим

# # Функція для отримання простих чисел, які не більші за 25
# def primes_less_than_25(numbers):
#     result = []  # Порожній список для зберігання результату
#     for num in numbers:  # Проходимо через усі числа в списку
#         if is_prime(num) and num <= 25:  # Якщо число просте і не перевищує 25
#             result.append(num)  # Додаємо його до результату
#     return result  # Повертаємо новий список

# # Основний код
# numbers = [i for i in range(1, 101)]  # Створюємо список чисел від 1 до 100
# filtered_primes = primes_less_than_25(numbers)  # Викликаємо функцію, щоб отримати прості числа ≤ 25
# print("Прості числа, які не більші за 25:")  # Виводимо підпис
# print(filtered_primes)  # Друкуємо результат
#-----------------------------------
#                                    ФУНКЦІЇ ВИЩОГО ПОРЯДКУ
#функція, як об'ект першого класу, він створюєтся динамічно, часто використовуєтся в програмуванні
# def sayHello():
#     name = input("What is your name?")
#     print("Hello", name)

# greeting = sayHello
# greeting()
#-----------------------------------
# customers = ["AdminArtem", "AdminIvan", "STUDENTMax", "STUDENTViktor", "Den"]
# def sayHello(customer):
#     if customer.find("admin") != -1:
#         print("hello admin -", customer)
#     elif customer.find("student") != -1:
#         print("hello student -", customer)
#     else:
#         print("hello ,", customer)
        
# def greetings(customlist,greetf):
#     for c in customlist:
#         greetf(c.lower())

# greetings(customers,sayHello)
#-----------------------------------
# def calcul_1(a, b):
#     return a**b+5-(a-b)**5
# def calcul_2(a, b):
#     return a**3+5-(a-b)**5
# def calcul_3(a, b):
#     return a*(7*b)+5-(a-b)**5

# def userchoice(c):
#     if c == 1:
#         return calcul_1
#     elif c == 2:
#         return calcul_2
#     elif c == 3:
#         return calcul_3
    
# x = 2
# y = 3
# for i in range(3):
#     userancw = int(input("Your choice: "))
#     mycalculation = userchoice(userancw)
#     print(mycalculation(x, y))
#-----------------------------------
#Факторіал = добуток натуральних чисел
#5! = 1*2*3*4*5
#4! = 3! * 4
#3! = 2! * 3
#2! = 1! * 2
#1! = !0 * 1
#!0 = 1
#-----------------------------------
#                                    РЕКУРСІЯ
# def factorialcalculator(n):
#     if n == 0:
#         return 1
#     else:
#         return n*factorialcalculator(n-1)
       
# print(factorialcalculator(4))
#-----------------------------------
#                                    ПОЛІНДРОМ
# def isstrpalind(mystr):
#     if len(mystr) == 0:
#         return True
#     else:
#         if mystr[0] == mystr[-1]:
#             return isstrpalind(mystr[1:-1])
#         else:
#             return False
        
# userstr = input("Print you word: ")
# if (isstrpalind(userstr.lower()) == True):
#     print(userstr, "is palindrome")
# else:
#     print(userstr, "isnt palindrome")
#-----------------------------------
#                                    Модуль 6. Функції
#                                       Частина 1
#                                       Завдання 1
# def display_quote():
#     print("\"Don't compare yourself with anyone in this world…")
#     print("if you do so, you are insulting yourself.\"")
#     print("Bill Gates")

# print(display_quote())
#-----------------------------------
#                                       Завдання 2
# start_num = int(input("Введіть початкове число: "))
# end_num = int(input("Введіть кінцеве число: "))


# def display_even_numbers(start, end):
#     """
#     Відображає всі парні числа між заданими числами включно.

#     param start: Початкове число.
#     param end: Кінцеве число.
#     """
#     # Переконаємося, що start менше за end
#     if start > end:
#         start, end = end, start

#     print("Парні числа між", start, end )
#     for number in range(start, end + 1):
#         if number % 2 == 0:
#             print(number, end=" ")
#     print() 

# display_even_numbers(start_num, end_num)
#-----------------------------------
#                                       Завдання 3
# def display_square(side_length, symbol, is_filled):
#     """
#     Відображає квадрат із заданого символу.

#     param side_length: Довжина сторони квадрата (ціле число).
#     param symbol: Символ, який використовується для створення квадрата.
#     param is_filled: Логічне значення. Якщо True, квадрат заповнений, якщо False, квадрат порожній.
#     """
#     if side_length < 1:
#         print("Довжина сторони квадрата має бути більше нуля.")
#         return

#     for i in range(side_length):
#         if is_filled or i == 0 or i == side_length - 1:
#             print(symbol * side_length)
#         else:
#             print(symbol + " " * (side_length - 2) + symbol)

# side = int(input("Введіть довжину сторони квадрата: "))
# symbol = input("Введіть символ для створення квадрата: ")
# is_filled = input("Квадрат заповнений? (True/False): ").strip().lower() == "true"
# display_square(side, symbol, is_filled)
#-----------------------------------
#                                       Завдання 4
# def find_minimum(a, b, c, d, e):
#     return min(a, b, c, d, e)

# result = find_minimum(10, 25, 5, 42, 8)
# print("Мінімальне число: ", result)
#-----------------------------------
#                                       Завдання 5
# def product_in_range(start, end):
#     #якщо межі переплутані, міняємо їх місцями
#     if start > end:
#         start, end = end, start #міняємо значення `start` і `end` місцями. Наприклад, якщо передано (25, 5), вони стануть (5, 25).
    
#     product = 1 #для збереження добутку чисел
#     for number in range(start, end + 1):
#         product *= number
    
#     return product

# result = product_in_range(25, 5)
# print("Добуток чисел у діапазоні: ", result)
#-----------------------------------
#                                       Завдання 6
# def count_digits(number):
#     #модуль числа, щоб працювати з від'ємними числами
#     number = abs(number)
#     #преобразуємо число в рядок і рахуємо кількість символів
#     return len(str(number))

# result = count_digits(34567)
# print("Кількість цифр у числі: ", result)
#-----------------------------------
#                                       Завдання 7
# def is_palindrome(number):
#     #перетворюємо число на рядок для зручності перевірки
#     number_str = str(abs(number))
#     #перевіряємо чи дорівнює рядок своєму перевернутому варіанту
#     return number_str == number_str[::-1]

# print(is_palindrome(123321))  # Виведе: True
# print(is_palindrome(546645))  # Виведе: True
# print(is_palindrome(421987))  # Виведе: False
# print(is_palindrome(-121))    # Виведе: True
#-----------------------------------                           
#                                    Модуль 6. Функції
#                                        Частина 3
#                                       Завдання 1
# def power(base, stepin):
#     if stepin == 0:
#         return 1
#     #рекурсивний випадок
#     elif stepin > 0:
#         return base * power(base, stepin - 1)
#     #якщо степінь від'ємна, обчислюємо як 1/(число в додатній степені)
#     else:
#         return 1 / power(base, abs(stepin))

# print(power(2, 3))  #8
# print(power(5, 0))  #1
# print(power(2, -2)) #0.25
#-----------------------------------    
#                                       Завдання 2
# a = int(input("Введіть число a: "))
# b = int(input("Введіть число b: "))

# def range_sum(a, b):
#     #якщо числа рівні, сума дорівнює самому числу
#     if a == b:
#         return a
#     #якщо a менше за b, додаємо a і викликаємо функцію з наступним числом
#     elif a < b:
#         return a + range_sum(a + 1, b)
#     #якщо a більше за b, додаємо b і викликаємо функцію з наступним числом
#     else:
#         return b + range_sum(a, b + 1)

# result = range_sum(a, b)
# print("Сума чисел у діапазоні від", a,"до", b, "дорівнює", result)
#-----------------------------------
#                                       Завдання 3
# n = int(input("Введіть кількість зірочок (N): "))

# def print_stars(n):
#     #якщо n дорівнює 0, нічого не виводимо
#     if n == 0:
#         return
#     #друкуємо одну зірочку і викликаємо функцію для n-1
#     print("*", end="")
#     print_stars(n - 1)

# print_stars(n)
#-----------------------------------
# def pow(a, b):
#     if b == 0:
#         return 1
#     return a * pow(a,b-1)
    
# num = int(input("print num "))
# exp = int(input("exponent"))
# print(pow(num,exp))
#-----------------------------------
# def sum_range(a, b):
#     if a == b:
#         return a
#     else:
#         return a + sum_range(a+1, b)

# a = int(input("print min num"))
# b = int(input("print max num"))

# print(sum_range(a,b))
#-----------------------------------
# def print_stars(n):
#     if n == 0:
#         return
#     print("*", end = "")
#     print_stars(n-1)

# num = int(input("print num stars"))
# print_stars(num)
#-----------------------------------
#                                     LAMBDA ЛЯМБДА
# def add10(x):
#     return x+10
# mynum = [1,2,3,5,12.4,7,8]
# for num in mynum:
#     print(add10(num))

# #lamda arg1, arg2, argn: вираз
#-----------------------------------
# mynum = [1,2,3,5,12.4,7,8]
# newnum = lambda x:x + 10
# for num in mynum:
#     print(newnum(num))
#-----------------------------------
# mynum = [1,2,5,12.4,4,7,8]
# for num in mynum:
#     print((lambda x:x + 10)(num))
#-----------------------------------
# students = [["Ivan", 5], ["Nik", 12], ["Oleg", 8], ["Kate", 6]]
# sortedstd = sorted(students, key = lambda x : x[1])
# print(sortedstd)
# students2 = [["Ivan", 5], ["Nik", 12], ["Oleg", 8], ["Kate", 6]]
# sortedstd2 = sorted(students2, key = lambda x : x[1])
# print(sortedstd2)
#-----------------------------------
# grntodollar = 42
# discount = 0.15
# pricedol = lambda x: x/grntodollar*(1-discount)
# pricegrn1 = float(input("print price1 in grn"))
# print(f"price = {pricedol(pricegrn1):.2f} $")
# pricegrn2 = float(input("print price2 in grn"))
# print(f"price = {pricedol(pricegrn2):.2f} $")
#-----------------------------------
# surname = input("Введіть ваше прізвище: ")
# name = input("Введіть ваше ім'я: ")

# capitalize_name = lambda x: x.capitalize()

# formatted_surname = capitalize_name(surname)
# formatted_name = capitalize_name(name)

# print("Ваше ім'я та прізвище: ", formatted_name,  formatted_surname)
#-----------------------------------
# firstname = input("Print name:")
# lastname = input("Print  name:")
# username = lambda firstname, lastname: f"Full user name: {firstname.title()} {lastname.title()}"
# print(username(firstname, lastname))
#-----------------------------------
# import random

# listnum = [random.randint(-10,10) for i in range(10)]
# print(listnum)
# sorted_num = sorted(listnum, key = lambda x : abs(x))
# print(sorted_num)
#-----------------------------------
#                               24.12.2024
#-----------------------------------
#                                  ФУНКЦІЇ ВИЩИХ ПОРЯДКІВ /MAP , FILTER, ZIP
# studbirthyear = [2007, 2008, 2010, 2009, 1925]
# studage = []
# for year in studbirthyear:
#     studage.append(2024-year)
# print(studage)
#-----------------------------------
# studbirthyear = [2007, 2008, 2010, 2009, 1925]
# studage = list(map(lambda x: 2024 - x, studbirthyear))
# print(studage)
#-----------------------------------
# usernum = int(input("Print num: "))
# print(abs(usernum)) #abs  - модуль числа
#-----------------------------------
# mynum = [1.2, -3.4, -10, 12, 5]

# sorted_mynum = sorted(mynum, key=lambda x: abs(x))

# print(sorted_mynum)
#-----------------------------------
# mynum = [1.2, -3.4, -10, 12, 5]

# print(sorted(mynum, key=abs))
#-----------------------------------
#                                   MAP
# map(func , iterable1, iterable2...)
#-----------------------------------
# userlog = ["ADMIN", "STUDENT", "teacheR", "User"]

# small_letters = list(map(lambda x: x.lower(), userlog))

# print(small_letters)
#-----------------------------------
# userlog = ["ADMIN", "STUDENT", "teacheR", "User"]
# userloglower = []
# for user in userlog:
#     userloglower.append(user.lower())
# print(userloglower)
#-----------------------------------
# userlog = ["ADMIN", "STUDENT", "teacheR", "User"]
# userlogslow = list(map(str.lower, userlog))
# print(userlogslow)
#-----------------------------------
# myvalue = ['1.2', '3', '-4.5', '6']
# mynum = list(map(float,myvalue))
# print(mynum)
#-----------------------------------
# myvalue = ['1.2', '30', '4.5', '67']
# mydigit = list(map(lambda x : int(x[0]), myvalue))
# print(myvalue)
#-----------------------------------
# numlist1 = [22,87,75]
# numlist2 = [7,4,9]
# result = list(map(lambda a, b : a ** b, numlist1, numlist2))
# print(result)
#-----------------------------------
#                                   FILTER
# price = [222,624,151,57,213,7,356,242] #>333
# newlist = []

# for i in price:
#     if i > 333:
#         newlist.append(i)

# print(newlist)
#-----------------------------------
# price = [222,624,151,57,213,7,356,242] 
# listnum = list(filter(lambda x : x >= 333, price))
# print(listnum)
#-----------------------------------
# userlog = ["123User45" , "UserStudent", "56Use", "USE23", "ADMINus"]
# userpass = ["123456", "22222", "11111", "qwerty", "admin"]
# for log, passw in zip(userlog, userpass):
#     print(f"login - {log}, password - {passw}")
#-----------------------------------
# list1 = [1,2,3,4,5]
# list2 = ["a","b","c","d","e"]
# list3 = ["!", "@", "$","#","?"]
# print(zip(list1,list2,list3))
# print(type(zip(list1,list2,list3)))
# print(list(zip(list1,list2,list3)))
#-----------------------------------
#                                   Завдання 1
# numbers = [1, 2, 3, 4, 5]

# #функція для піднесення до куба
# def cube(x):
#     return x ** 3

# #використовуємо map
# cubes = list(map(cube, numbers))

# print(cubes)
#-----------------------------------
#                                   Завдання 2
# numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9]

# #функція для перевірки непарності числа
# def nepar(x):
#     return x % 2 != 0

# #filter для фільтрації непарних чисел
# nepar_numbers = list(filter(nepar, numbers))

# print(nepar_numbers)
#-----------------------------------
#                                  Модуль 6. Функції
#                                     Частина 2
#                                     Завдання 1
# def product_of_list(numbers):
#     """
#     добуток елементів списку цілих чисел.
#     :param numbers: список цілих чисел
#     :return: добуток елементів списку
#     """
#     if not numbers:
#         return 1  #якщо список порожній, повертаємо 1

#     product = 1
#     for num in numbers:
#         product *= num

#     return product

# list = [2, 5, 4]
# result = product_of_list(list)
# print("Добуток елементів списку ",list,"=", result)
#-----------------------------------
#                                     Завдання 2

#-----------------------------------
#                                     Завдання 3
# def is_prime(n):
#     "повертає True, якщо число просте, інакше False."
#     if n <= 1:
#         return False
#     if n == 2:
#         return True
#     if n % 2 == 0:
#         return False
#     for i in range(3, int(n**0.5) + 1, 2):
#         if n % i == 0:
#             return False
#     return True

# def count_primes(numbers):
#     "Повертає кількість простих чисел у списку цілих."
#     count = 0
#     for number in numbers:
#         if is_prime(number):
#             count += 1
#     return count

# numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# print(count_primes(numbers))
#-----------------------------------
#                                     Завдання 4
# def remove_number(numbers, target):
#     count = numbers.count(target)  #підраховуємо кількість входжень числа
#     while target in numbers:  #поки є число target у списку
#         numbers.remove(target)  #видаляємо перше входження числа
#     return count

# numbers = [1, 2, 3, 2, 4, 2, 5]
# target = 1
# deleted_count = remove_number(numbers, target)
# print("Кількість видалених елементів: ", deleted_count)
# print("Оновлений список: ", numbers)
#-----------------------------------
#                                     Завдання 5
# def merge_lists(list1, list2):
#     return list1 + list2

# list1 = [1, 2, 3]
# list2 = [4, 5, 6]
# merged_list = merge_lists(list1, list2)
# print("Об'єднаний список: ", merged_list)
#-----------------------------------
#                                     Завдання 6
# def power_elements(numbers, exponent):
#     return [num ** exponent for num in numbers]

# # Приклад використання
# numbers = [1, 2, 3, 4, 5]
# exponent = 3
# result = power_elements(numbers, exponent)
# print("Результати ступеня: ",result)
#                                    Модуль 6. Функції
#                                        Частина 3
#-----------------------------------
#                                       Завдання 1
# def find_common_divisor(a, b):
#     if b == 0:
#         return a
#     else:
#         return find_common_divisor(b, a % b)

# a = 56
# b = 98
# result = find_common_divisor(a, b)
# print("Найбільший спільний дільник для ",a, "і", b, ":",result)
#-----------------------------------
#                                       Завдання 2
# import random

# def count_bulls_and_cows(secret, guess):
#     bulls = sum(1 for i in range(4) if secret[i] == guess[i])  #бики (правильні цифри на правильних місцях)
#     cows = sum(1 for digit in guess if digit in secret) - bulls  # Корови (правильні цифри, але не на місці)
#     return bulls, cows

# def guess_number(secret, attempts=0):
#     guess = input("Вгадайте чотиризначне число: ")
    
#     #перевірка на правильність введеного числа (тільки цифри)
#     if len(guess) != 4 or not guess.isdigit():
#         print("Введіть чотиризначне число!")
#         return guess_number(secret, attempts)  #якщо введено неправильно, знову викликаємо функцію
    
#     bulls, cows = count_bulls_and_cows(secret, guess)
    
#     if bulls == 4:  #якщо всі цифри вгадані правильно (4 бики)
#         print("Вітаємо! Ви вгадали число за ",attempts + 1, "спроб.")
#         return
    
#     print("Бики: ",bulls, "Корови: ",cows)
    
#     #рекурсивний виклик, збільшуючи кількість спроб
#     guess_number(secret, attempts + 1)

# def main():
#     secret = random.randint(1000, 9999) #генерація випадкового чотиризначного числа
#     secret = str(secret) #перетворення числа в рядок для зручності порівняння
#     print("Вітаємо в грі 'Бики і корови'!")
#     guess_number(secret) #виклик функції для вгадування числа

# print(main())
#-----------------------------------
#                                       Завдання 3


#-----------------------------------
#-----------------------------------
#-----------------------------------
#                                   Exception
# try:
#     amount = int(input("Enter the amount of received items: "))
#     items_type = input("specify the type of received items")
#     print(amount,items_type)
# except:
#     print("amount should be an integer")
#-----------------------------------
# try:
#     amount = int(input("Enter the amount of received items: "))
#     itemps_type = input("Specify the type of received items: ")
#     parts_num =int(input("Enter the num of parts: "))
#     parts_amount = amount / parts_num
#     print("Supply of", amount, itemps_type, "Saved")
#     print("Each of", parts_num, "Parts consits of", parts_amount, itemps_type)
# except ValueError:
#     print("Amount should be an integer")
# except ZeroDivisionError:
#     print("You cannot divide")
# finally:
#     print("The program has finished")
#-----------------------------------
# try:
#     apples = int(input("Enter the amount of apples you have: "))
#     if apples < 0:
#          raise Exception
#     print("You have", apples, "apples")
# except Exception:
#      print("you cant have negativ apples")
#-----------------------------------
# try:
#     raise TypeError
# except ValueError:
#     print("improrer value was obtained")
# except TypeError:
#     print("improrer type was obtained")
# except Exception:
#     print("hmm something went wrong")
#-----------------------------------
# try:
#     amount = int(input("Enter the amount of received items: "))
#     itemps_type = input("Specify the type of received items: ")
#     parts_num =int(input("Enter the num of parts: "))
#     parts_amount = amount / parts_num
#     print("Supply of", amount, itemps_type, "Saved")
#     print("Each of", parts_num, "Parts consits of", parts_amount, itemps_type)
# except (ValueError, ZeroDivisionError):
#     print("Improrer value was obtained")
# finally:
#     print("The program has finished")
#-----------------------------------
# try: 
#     x = 1/0
# except Exception as ex:
#     print(type(ex).__name__) #ZeroDivisionError
#-----------------------------------
# try:
#     apples = int(input("Enter the amount of apples you have: "))
#     if apples < 0:
#          raise Exception("you cant have negativ apples")
#     parts_num = int(input("Enter the num of parts: "))
#     parts_amount = apples / parts_num
#     print("You have ", apples, "apples")
#     print(f"each of {parts_num}, parts consists of {parts_amount} apples")
# except (ZeroDivisionError, ValueError):
#     print("Improper value was obtained")
# except Exception as ex:
#     print(ex)
# except:
#     print("Hmm something went wrong")
# finally:
#     print("The program has finished")
#-----------------------------------
#                                    Модуль 7.  Винятки
#                                       Частина 1
#-----------------------------------
#                                       Завдання 1
# try:
#     numerator = int(input("Enter the numerator: "))
#     denominator = int(input("Enter the denominator: "))
#     #обчислюємо частку
#     result = numerator / denominator
#     print("The result of division is: ", result)
    
# except ZeroDivisionError:
#     #обробка помилки ділення на нуль
#     print("Error: Division by zero is not allowed.")
# except ValueError:
#     #обробка помилки некоректного вводу
#     print("Error, please enter valid numeric values.")
# finally:
#     print("Program has completed.")
#-----------------------------------
#                                       Завдання 2
#                         Перша версія: Обробка винятків зовні функції
# def divide_numbers(a, b):
#     return a / b

# try:
#     numerator = int(input("Enter the numerator: "))
#     denominator = int(input("Enter the denominator: "))
    
#     #викликаємо функцію для ділення
#     result = divide_numbers(numerator, denominator)
#     print("The result of division is: ", result)

# except ZeroDivisionError:
#     print("Error: Division by zero is not allowed.")

# except ValueError:
#     print("Error: Please enter valid numeric values.")

# finally:
#     print("Program has completed.")
#-----------------------------------
#                        Друга версія: Обробка винятків усередині функції  
# def divide_numbers(a, b):
#     try:
#         return a / b
#     except ZeroDivisionError:
#         print("Error: Division by zero is not allowed.")
#         return None #повертаємо None, якщо сталася помилка

#     except Exception as ex:
#         print("An unexpected error occurred: ", ex)
#         return None #повертаємо None, якщо сталася помилка

# try:
#     numerator = int(input("Enter the numerator: "))
#     denominator = int(input("Enter the denominator: "))
    
#     #викликаємо функцію
#     result = divide_numbers(numerator, denominator)
#     if result is not None:  #якщо результат успішний
#         print("The result of division is: ", result)

# except ValueError:
#     print("Error: Please enter valid numeric values.")

# finally:
#     print("Program has completed.")
#-----------------------------------
#                                       Завдання 3
# try:
#     user_input = int(input("Enter a value: "))
    
#     #намагаємося перетворити рядок на число
#     number = int(user_input)
#     print("The value you entered is a valid number: ", number)

# except ValueError:
#     #обробка помилки при неможливості перетворення
#     print("Error: The input cannot be converted to a number.")

# finally:
#     print("Program has completed.")
#-----------------------------------
#                                       Завдання 4
#                         Перша версія: Обробка винятків зовні функції
# def convert_to_number(string):
#     #намагаємося перетворити рядок на число
#     return int(string)

# try:
#     user_input = input("Enter a value: ")
    
#     #викликаємо функцію для перетворення
#     number = convert_to_number(user_input)
#     print("The value you entered is a valid number: ",number)

# except ValueError:
#     #обробка помилки при неможливості перетворення
#     print("Error: The input cannot be converted to a number.")

# finally:
#     print("Program has completed.")
#-----------------------------------
#                         Друга версія: Обробка винятків усередині функції
# def convert_to_number(string):
#     try:
#         #cпроба перетворити рядок на число
#         number = int(string)
#         print("The value you entered is a valid number: ", number)
#     except ValueError:
#         #обробка помилки при неможливості перетворення
#         print("Error: The input cannot be converted to a number.")

# user_input = input("Enter a value: ")

# convert_to_number(user_input)
#-----------------------------------
#                                   Модуль 7. Винятки
#                                      Частина 1
#-----------------------------------
#                                      Завдання 1
# def imyatavik():
#     try:
#         name = input("Введіть своє ім'я: ")
#         age = int(input("Введіть свій вік: "))
        
#         if age < 0 or age > 130: #коректність віку
#             raise ValueError
#         print("Некоректний вік. Вік має бути у межах від 0 до 130.")
        
#         print("Привіт,", name, "! Твій вік — ", age, ".")#привітання
        
#     except ValueError:
#         print("Помилка")

# print(imyatavik())
#-----------------------------------
#                                      Завдання 2
#Перша версія (обробка винятку зовні функції):
#-----------------------------------
# def format_greeting(name, age):
#     if age < 0 or age > 130:
#         raise ValueError("Некоректний вік. Вік має бути у межах від 0 до 130.")
#     return "Привіт, ", name, "! Твій вік — ", age

# try:
#     name = input("Введіть своє ім'я: ")
#     age = int(input("Введіть свій вік: "))
#     greeting = format_greeting(name, age)
#     print(greeting)
# except ValueError:
#     print("Помилка")
#-----------------------------------
#Друга версія (обробка винятку всередині функції):
#-----------------------------------
# def format_greeting_with_error_handling(name, age):
#     try:
#         if age < 0 or age > 130:
#             raise ValueError("Некоректний вік. Вік має бути у межах від 0 до 130.")
#         return "Привіт, ", name, "! Твій вік — ", age
#     except ValueError:
#         return "Помилка"

# name = input("Введіть своє ім'я: ")
# try:
#     age = int(input("Введіть свій вік: "))
# except ValueError:
#     print("Помилка: Вік має бути числом.")
# else:
#     greeting = format_greeting_with_error_handling(name, age)
#     print(greeting)
#-----------------------------------
#                                      Завдання 3
# def get_positive_numbers():
#     try:
#         numbers = []
#         print("Введіть числа (щоб завершити, натисніть Enter без введення числа):")
        
#         while True:
#             user_input = input("Введіть число: ")
#             if user_input == "":  #завершення вводу
#                 break
            
#             number = float(user_input)
#             if number <= 0:
#                 raise ValueError("Виявлено від'ємне або нульове значення.")
#             numbers.append(number)
        
#         if not numbers:
#             print("Список порожній, немає чисел для аналізу.")
#         else:
#             print("Сума всіх чисел у списку: ",sum(numbers))
    
#     except ValueError:
#         print("Помилка")
#     except Exception:
#         print("Несподівана помилка")

# print(get_positive_numbers())
#-----------------------------------
#raise = викликає помилку
# import random

# def drawboard(board):
#     print("   |   |")
#     print(" "+board[7]+" | "+board[8]+" | "+board[9])
#     print("   |   |")
#     print("---+---+---")
#     print("   |   |")    
#     print(" "+board[4]+" | "+board[5]+" | "+board[6])
#     print("   |   |")
#     print("---+---+---")
#     print("   |   |")    
#     print(" "+board[1]+" | "+board[2]+" | "+board[3])
#     print("   |   |")    

# board = [' ']*10
# board[5] = "X"
# board[7] = "O"
# drawboard(board)
# board[1] = "O"
# drawboard(board)
#-----------------------------------
                                    #"ГРА ХРЕСТИКИ ТА НОЛІ"
#-----------------------------------
# import random

# def drawboard(board):
#     print("   |   |")
#     print(" "+board[7]+" | "+board[8]+" | "+board[9])
#     print("   |   |")
#     print("---+---+---")
#     print("   |   |")
#     print(" "+board[4]+" | "+board[5]+" | "+board[6])
#     print("   |   |")
#     print("---+---+---")
#     print("   |   |")
#     print(" "+board[1]+" | "+board[2]+" | "+board[3])
#     print("   |   |")

# def inputplayerletter():
#     letter = ""
#     while not(letter == 'X' or letter == 'O'):
#         print("Обери Х або О")
#         letter = input().upper()
#     if letter == 'X':
#         return ['X', 'O']
#     else:
#         return ['O', 'X']

# def whogofirst():
#     if random.randint(0,1) == 0:
#         return 'computer'
#     else:
#         return 'player'

# def playagain():
#     print("продовжити гру, yes або no")
#     return input().lower().startswith('y')

# def makemove(board,letter,move):
#     board[move]=letter

# def iswinner(bo,le):
#     return((bo[7]==le and bo[8]==le and bo[9]==le)or
#            (bo[4]==le and bo[5]==le and bo[6]==le)or
#            (bo[1]==le and bo[2]==le and bo[3]==le)or
#            (bo[7]==le and bo[4]==le and bo[1]==le)or
#            (bo[8]==le and bo[5]==le and bo[2]==le)or
#            (bo[9]==le and bo[6]==le and bo[3]==le)or
#            (bo[7]==le and bo[5]==le and bo[3]==le)or
#            (bo[9]==le and bo[5]==le and bo[1]==le))

# def getboardcopy(board):
#     dupeboard = []
#     for i in board:
#         dupeboard.append(i)
#     return dupeboard

# def isspacefree(board,move):
#     return board[move] == ' '

# def getplayermove(board):
#     move = ' '
#     while move not in '1 2 3 4 5 6 7 8 9'.split() or not isspacefree(board,int(move)):
#         print("твій наступний хід, обери від 1 до 9")
#         move = input()
#     return int(move)

# def choserandommove(board,moveslist):
#     possiblemoves = []
#     for i in moveslist:
#         if isspacefree(board,i):
#             possiblemoves.append(i)
#     if len(possiblemoves) != 0:
#         return random.choice(possiblemoves)
#     else:
#         return None
# #ai 
# def getcomputermove(board,computerletter):
#     if computerletter == 'X':
#         playerletter == 'O'
#     else:
#         playerletter == 'X'
    
#     #перевірка чи може комп виграти наступним кроком
#     for i in range(1,10):
#         copy = getboardcopy(board)
#         if isspacefree(copy,i):
#             makemove(copy,computerletter,i)
#             if iswinner(copy,computerletter):
#                 return i
#     #перевірка чи виграє гравець наступним кроком, і заблокувати йому виграш
#     for i in range(1,10):
#         copy = getboardcopy(board)
#         if isspacefree(copy,i):
#             makemove(copy,playerletter,i)
#             if iswinner(copy,playerletter):
#                 return i    
#     #зайняти кут
#     move = choserandommove(board,[1,3,7,9])
#     if move != None:
#         return move
#     #зайняти центр
#     if isspacefree(board,5):
#         return 5
#     #зайняти бокову сторону
#     return choserandommove(board,[2,4,6,8])
# def isboardfull(board):
#     for i in range(1,10):
#         if isspacefree(board,i):
#             return False
#     return True

# print("гра хрестик - нуль")
# while True:
#     theboard = [' ']*10
#     playerletter,computerletter = inputplayerletter()
#     turn = whogofirst()
#     print("рандом обрав, що першим ходе - ", turn)
#     gameisplaying = True
#     while gameisplaying:
#         if turn == 'player':
#             drawboard(theboard)
#             move = getplayermove(theboard)
#             makemove(theboard,playerletter,move)
#             if iswinner(theboard,playerletter):
#                 drawboard(theboard)
#                 print("тобі вдалось обіграти штучний інтелект")
#                 gameisplaying = False
#             else:
#                 if isboardfull(theboard):
#                     drawboard(theboard)
#                     print("сьогодні нічія")
#                     break
#                 else:
#                     turn = 'computer'
#         else:
#             move = getcomputermove(theboard,computerletter)
#             makemove(theboard,computerletter,move)

#             if iswinner(theboard,computerletter):
#                 drawboard(theboard)
#                 print("комп виграв, користувач плакі плакі")
#                 gameisplaying = False
#             else:
#                 if isboardfull(theboard):
#                     drawboard(theboard)
#                     print("нічія")
#                     break
#                 else:
#                     turn = 'player'
#     if not playagain():
#         break
#-----------------------------------
                                    #"ГРА ХРЕСТИКИ ТА НОЛІ але ЗІ СКЛАДНОСТЯМИ"
#-----------------------------------   
# import random

# def drawboard(board):
#     print("   |   |")
#     print(" " + board[7] + " | " + board[8] + " | " + board[9])
#     print("   |   |")
#     print("---+---+---")
#     print("   |   |")
#     print(" " + board[4] + " | " + board[5] + " | " + board[6])
#     print("   |   |")
#     print("---+---+---")
#     print("   |   |")
#     print(" " + board[1] + " | " + board[2] + " | " + board[3])
#     print("   |   |")

# def inputplayerletter():
#     letter = ""
#     while not (letter == 'X' or letter == 'O'):
#         print("Обери Х або О")
#         letter = input().upper()
#     if letter == 'X':
#         return ['X', 'O']
#     else:
#         return ['O', 'X']

# def whogofirst():
#     if random.randint(0, 1) == 0:
#         return 'computer'
#     else:
#         return 'player'

# def playagain():
#     print("Продовжити гру? yes або no")
#     return input().lower().startswith('y')

# def makemove(board, letter, move):
#     board[move] = letter

# def iswinner(bo, le):
#     return ((bo[7] == le and bo[8] == le and bo[9] == le) or
#             (bo[4] == le and bo[5] == le and bo[6] == le) or
#             (bo[1] == le and bo[2] == le and bo[3] == le) or
#             (bo[7] == le and bo[4] == le and bo[1] == le) or
#             (bo[8] == le and bo[5] == le and bo[2] == le) or
#             (bo[9] == le and bo[6] == le and bo[3] == le) or
#             (bo[7] == le and bo[5] == le and bo[3] == le) or
#             (bo[9] == le and bo[5] == le and bo[1] == le))

# def getboardcopy(board):
#     return board[:]

# def isspacefree(board, move):
#     return board[move] == ' '

# def getplayermove(board):
#     move = ' '
#     while move not in '1 2 3 4 5 6 7 8 9'.split() or not isspacefree(board, int(move)):
#         print("Твій наступний хід, обери від 1 до 9")
#         move = input()
#     return int(move)

# def choserandommove(board, moveslist):
#     possiblemoves = [i for i in moveslist if isspacefree(board, i)]
#     return random.choice(possiblemoves) if possiblemoves else None

# def getcomputermove_easy(board):
#     return choserandommove(board, range(1, 10))

# def getcomputermove_medium(board, computerletter):
#     if computerletter == 'X':
#         playerletter = 'O'
#     else:
#         playerletter = 'X'

#     # Середній рівень: блокує виграш гравця або намагається виграти
#     for i in range(1, 10):
#         copy = getboardcopy(board)
#         if isspacefree(copy, i):
#             makemove(copy, computerletter, i)
#             if iswinner(copy, computerletter):
#                 return i

#     for i in range(1, 10):
#         copy = getboardcopy(board)
#         if isspacefree(copy, i):
#             makemove(copy, playerletter, i)
#             if iswinner(copy, playerletter):
#                 return i

#     return choserandommove(board, range(1, 10))

# def getcomputermove_hard(board, computerletter):
#     if computerletter == 'X':
#         playerletter = 'O'
#     else:
#         playerletter = 'X'

#     for i in range(1, 10):
#         copy = getboardcopy(board)
#         if isspacefree(copy, i):
#             makemove(copy, computerletter, i)
#             if iswinner(copy, computerletter):
#                 return i

#     for i in range(1, 10):
#         copy = getboardcopy(board)
#         if isspacefree(copy, i):
#             makemove(copy, playerletter, i)
#             if iswinner(copy, playerletter):
#                 return i

#     move = choserandommove(board, [1, 3, 7, 9])
#     if move:
#         return move

#     if isspacefree(board, 5):
#         return 5

#     return choserandommove(board, [2, 4, 6, 8])

# def isboardfull(board):
#     return all(not isspacefree(board, i) for i in range(1, 10))

# def choose_difficulty():
#     print("Оберіть рівень складності: легкий, середній, тяжкий")
#     difficulty = input().lower()
#     while difficulty not in ['легкий', 'середній', 'тяжкий']:
#         print("Невірний вибір. Оберіть: легкий, середній, тяжкий")
#         difficulty = input().lower()
#     return difficulty

# def getcomputermove(board, computerletter, difficulty):
#     if difficulty == 'легкий':
#         return getcomputermove_easy(board)
#     elif difficulty == 'середній':
#         return getcomputermove_medium(board, computerletter)
#     elif difficulty == 'тяжкий':
#         return getcomputermove_hard(board, computerletter)

# print("Гра хрестики-нулики")
# while True:
#     theboard = [' '] * 10
#     playerletter, computerletter = inputplayerletter()
#     turn = whogofirst()
#     print("Рандом обрав, що першим ходить -", turn)
#     difficulty = choose_difficulty()
#     gameisplaying = True

#     while gameisplaying:
#         if turn == 'player':
#             drawboard(theboard)
#             move = getplayermove(theboard)
#             makemove(theboard, playerletter, move)

#             if iswinner(theboard, playerletter):
#                 drawboard(theboard)
#                 print("Тобі вдалось обіграти штучний інтелект!")
#                 gameisplaying = False
#             else:
#                 if isboardfull(theboard):
#                     drawboard(theboard)
#                     print("Сьогодні нічия.")
#                     break
#                 else:
#                     turn = 'computer'
#         else:
#             move = getcomputermove(theboard, computerletter, difficulty)
#             makemove(theboard, computerletter, move)

#             if iswinner(theboard, computerletter):
#                 drawboard(theboard)
#                 print("Комп'ютер виграв. Спробуй ще раз!")
#                 gameisplaying = False
#             else:
#                 if isboardfull(theboard):
#                     drawboard(theboard)
#                     print("Нічия.")
#                     break
#                 else:
#                     turn = 'player'

#     if not playagain():
#         break
#-----------------------------------   
#28.02.2025. Последний урок по Python
# import random
# mylist = [random.randint(1,100) for i in range(100)]
# my_list_num = list(map(lambda x: f"згенероване число{x}\n", mylist))
# with open("list_num.txt", "w") as file:
#     file.writelines(my_list_num)
#-----------------------------------
#                                   Python high(12б.)
# import json
# import os

# class EmployeeManagementSystem:
#     def __init__(self, file_name):
#         self.file_name = file_name
#         self.employees = []
#         self.load_data()

#     def load_data(self):
#         if os.path.exists(self.file_name):
#             try:
#                 with open(self.file_name, 'r') as file:
#                     self.employees = json.load(file)
#             except json.JSONDecodeError:
#                 print("Помилка завантаження даних із файлу. Створено порожній список.")
#         else:
#             print("Файл не знайдено. Створено новий список співробітників.")

#     def save_data(self):
#         with open(self.file_name, 'w') as file:
#             json.dump(self.employees, file, ensure_ascii=False, indent=4)

#     def add_employee(self):
#         surname = input("Введіть прізвище: ")
#         name = input("Введіть ім'я: ")
#         try:
#             age = int(input("Введіть вік: "))
#             position = input("Введіть посаду: ")
#             salary = float(input("Введіть заробітну плату: "))
#             self.employees.append({
#                 "Прізвище": surname,
#                 "Ім'я": name,
#                 "Вік": age,
#                 "Посада": position,
#                 "Зарплата": salary
#             })
#             print("Співробітника додано успішно!")
#         except ValueError:
#             print("Некоректний ввід. Спробуйте ще раз.")

#     def edit_employee(self):
#         surname = input("Введіть прізвище співробітника для редагування: ")
#         for emp in self.employees:
#             if emp["Прізвище"].lower() == surname.lower():
#                 print("Поточні дані: ", emp)
#                 emp["Ім'я"] = input("Введіть нове ім'я: ") or emp["Ім'я"]
#                 try:
#                     emp["Вік"] = int(input("Введіть новий вік: ") or emp["Вік"])
#                     emp["Посада"] = input("Введіть нову посаду: ") or emp["Посада"]
#                     emp["Зарплата"] = float(input("Введіть нову зарплату: ") or emp["Зарплата"])
#                     print("Дані успішно оновлено!")
#                 except ValueError:
#                     print("Некоректний ввід. Редагування скасовано.")
#                 return
#         print("Співробітника з таким прізвищем не знайдено.")

#     def delete_employee(self):
#         surname = input("Введіть прізвище співробітника для видалення: ")
#         for emp in self.employees:
#             if emp["Прізвище"].lower() == surname.lower():
#                 self.employees.remove(emp)
#                 print("Співробітника видалено успішно!")
#                 return
#         print("Співробітника з таким прізвищем не знайдено.")

#     def search_by_surname(self):
#         surname = input("Введіть прізвище для пошуку: ")
#         for emp in self.employees:
#             if emp["Прізвище"].lower() == surname.lower():
#                 print(emp)
#                 return emp
#         print("Співробітника з таким прізвищем не знайдено.")

#     def search_by_letter(self):
#         letter = input("Введіть першу літеру прізвища: ").lower()
#         results = [emp for emp in self.employees if emp["Прізвище"].lower().startswith(letter)]
#         if results:
#             for emp in results:
#                 print(emp)
#             return results
#         else:
#             print("Співробітників із такою літерою не знайдено.")

#     def search_by_age(self):
#         try:
#             age = int(input("Введіть вік для пошуку: "))
#             results = [emp for emp in self.employees if emp["Вік"] == age]
#             if results:
#                 for emp in results:
#                     print(emp)
#                 return results
#             else:
#                 print("Співробітників із таким віком не знайдено.")
#         except ValueError:
#             print("Некоректний ввід. Вік має бути числом.")

#     def save_search_results(self, results):
#         if results:
#             file_name = input("Введіть назву файлу для збереження результатів пошуку: ")
#             with open(file_name, 'w') as file:
#                 json.dump(results, file, ensure_ascii=False, indent=4)
#             print("Результати пошуку збережено у файл.")
#         else:
#             print("Немає даних для збереження.")

#     def display_all(self):
#         if self.employees:
#             for emp in self.employees:
#                 print(emp)
#         else:
#             print("Список співробітників порожній.")

#     def menu(self):
#         while True:
#             print("\nМеню:")
#             print("1. Додати співробітника")
#             print("2. Редагувати співробітника")
#             print("3. Видалити співробітника")
#             print("4. Пошук за прізвищем")
#             print("5. Пошук за літерою прізвища")
#             print("6. Пошук за віком")
#             print("7. Вивести всіх співробітників")
#             print("8. Зберегти список співробітників")
#             print("9. Вийти")
#             choice = input("Оберіть дію: ")

#             if choice == "1":
#                 self.add_employee()
#             elif choice == "2":
#                 self.edit_employee()
#             elif choice == "3":
#                 self.delete_employee()
#             elif choice == "4":
#                 result = self.search_by_surname()
#                 if result:
#                     self.save_search_results([result])
#             elif choice == "5":
#                 results = self.search_by_letter()
#                 self.save_search_results(results)
#             elif choice == "6":
#                 results = self.search_by_age()
#                 self.save_search_results(results)
#             elif choice == "7":
#                 self.display_all()
#             elif choice == "8":
#                 self.save_data()
#                 print("Дані збережено.")
#             elif choice == "9":
#                 self.save_data()
#                 print("Програма завершена. Дані збережено у файл.")
#                 break
#             else:
#                 print("Некоректний вибір. Спробуйте ще раз.")

# if __name__ == "__main__":
#     file_name = input("Введіть назву файлу для завантаження (або залиште порожнім для створення нового): ") or "employees.json"
#     system = EmployeeManagementSystem(file_name)
#     system.menu()
#-----------------------------------
# def zapoln_slovar():
#     dictionary = {}
#     print("Заповнення словника. Введіть пари ключ/значення (порожній рядок або 'stop' для завершення):")
#     while True:
#         user_input = input("Введіть ключ: ")
#         if user_input.lower() == 'stop' or user_input == "":
#             break
#         value = input("Введіть значення: ")
#         dictionary[user_input] = value
#     return dictionary

# def display_slovar(dictionary):
#     print("\nВесь словник:")
#     for key in dictionary:
#         value = dictionary[key]
#         print(f"{key}: {value}")

# def search_value(dictionary):
#     key = input("Введіть ключ для пошуку значення: ")
#     try:
#         print(f"Значення: {dictionary[key]}")
#     except KeyError:
#         print("Помилка: Ключ не знайдено у словнику.")

# def zamena_value(dictionary):
#     key = input("Введіть ключ для заміни значення: ")
#     if key in dictionary:
#         value = input("Введіть нове значення: ")
#         dictionary[key] = value
#         print("Значення оновлено.")
#     else:
#         print("Помилка: Ключ не знайдено у словнику.")

# def delete_element(dictionary):
#     key = input("Введіть ключ для видалення: ")
#     if key in dictionary:
#         dictionary.pop(key)
#         print("Елемент видалено.")
#     else:
#         print("Помилка: Ключ не знайдено у словнику.")

# def main():
#     dictionary = zapoln_slovar()

#     while True:
#         print("\nМеню:")
#         print("1. Відобразити весь словник")
#         print("2. Знайти значення за ключем")
#         print("3. Замінити значення за ключем")
#         print("4. Видалити елемент за ключем")
#         print("5. Завершити роботу")

#         choice = input("Оберіть дію (1-5): ")

#         if choice == "1":
#             display_slovar(dictionary)
#         elif choice == "2":
#             search_value(dictionary)
#         elif choice == "3":
#             zamena_value(dictionary)
#         elif choice == "4":
#             delete_element(dictionary)
#         elif choice == "5":
#             print("Роботу завершено. До побачення!")
#             break
#         else:
#             print("Некоректний вибір. Спробуйте ще раз.")

# print(main())
#-----------------------------------
                                    #lambda1.docx
#                                   Базовий рівень
#                                    Завдання 1
# sum_func = lambda a, b: a + b
# result = sum_func(7, 5)
# print(result)
#-----------------------------------
#                                    Завдання 2
# even_or_odd = lambda x: "Парне" if x % 2 == 0 else "Непарне"
# print(even_or_odd(4))  # Виведе: Парне
# print(even_or_odd(7))  # Виведе: Непарне
#-----------------------------------
#                                    Завдання 3
# factorial = lambda n: 1 if n == 0 else n * factorial(n - 1)
# print(factorial(5))
#-----------------------------------
#                                    Завдання 4
# multiple_of_3_and_5 = lambda x: x % 3 == 0 and x % 5 == 0
# print(multiple_of_3_and_5(15))
# print(multiple_of_3_and_5(10)) 
# print(multiple_of_3_and_5(30))  
#-----------------------------------
#                                   Середній рівень
#                                    Завдання 1
# words = ["apple", "banana", "cherry", "date"]
# lengths = list(map(lambda word: len(word), words))
# print(lengths)
#-----------------------------------
#                                    Завдання 2
# words = ["apple", "kiwi", "banana", "pear"]
# sorted_words = sorted(words, key=lambda word: len(word))
# print(sorted_words)  # Виведе: ['kiwi', 'pear', 'apple', 'banana']
#-----------------------------------
#                                    Завдання 3
# cube_dict = {x: (lambda n: n ** 3)(x) for x in range(1, 6)}
# print(cube_dict)
#-----------------------------------
#                                    Завдання 4
# coordinates = [(1, 2), (3, 5), (0, 0), (-1, 4)]
# sorted_coordinates = sorted(coordinates, key=lambda point: (point[0]**2 + point[1]**2)**0.5)
# print(sorted_coordinates)
#-----------------------------------
#                                   Вищий  рівень
#                                    Завдання 1
# sentence = "Apple is a tasty fruit"
# words = sentence.split()
# count = len(list(filter(lambda word: word[0].lower() in 'aeiou', words)))
# print(count)
#-----------------------------------
#                                    Завдання 2
# numbers = ["123", "45", "6789", "0"]
# filtered_numbers = list(filter(lambda x: int(x) > 50, numbers))
# print(filtered_numbers)
#-----------------------------------