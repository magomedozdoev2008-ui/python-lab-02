while True:
    num1 = int(input("Введите первое число: "))
    num2 = int(input("Введите второе число: "))
    num3 = int(input("Введите третье число: "))

    if num1 % 2 == 0 or num2 % 2 == 0 or num3 % 2 == 0:
        print("Результат: Да, среди заданных чисел есть чётные:")
        
        if num1 % 2 == 0:
            print(num1)
        if num2 % 2 == 0:
            print(num2)
        if num3 % 2 == 0:
            print(num3)
            
    else:
        print("Результат: Нет, среди заданных чисел нет чётных (все числа нечётные).")