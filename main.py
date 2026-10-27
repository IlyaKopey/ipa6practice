"""Практическая работа 4 - ветки в Git и массивы"""

from random import randint


def print_array(array):
    """Функция по показу массива"""

    array_height = len(array)
    for line in range(array_height):
        print(array[line])

def create_array(user_height, user_width, choice):
    """Функуия создания массива по данным пользователя"""


    if choice == 1:
        array = []
        for line in range(user_height):
            array.append([number for number in range(user_width)])
            for index in range(user_width):
                array[line][index] = int(input(f'Введите число {line + 1} строки,'
                                              f' {index + 1} столбца: '))
        return array
    elif choice == 2:
        array = []
        for line in range(user_height):
            array.append([number for number in range(user_width)])
            for index in range(user_width):
                array[line][index] = randint(1,100)
        return array
    elif choice == 3:
        print('Возвращение...')
    else:
        print('Такого варианта нет!')


def main():
    """Основная функция программы"""

    print('Добро пожаловать в программу по массивам!')
    print('На выбор есть следующие пункты: ')
    print('1. Ввод размера массива')
    print('2. Создание массива')
    print('3. Просмотр созданного массива')
    print('4. Выполнение функций')
    print('5. Выход')
    flag = True
    user_width = 0
    user_height = 0
    array = []
    while flag:
        try:
            choice = int(input('Выберите нужный вариант (от 1 до 5): '))
            if choice == 1:
                user_width = int(input('Введите ширину массива: '))
                user_height = int(input('Введите высоту массива: '))
                print('Размеры сохранены!')
            elif choice == 2:
                if user_width == user_height == 0:
                    print('Вы еще не ввели размеры массива!')
                else:
                    try:
                        print('Как вы хотите создать массив?')
                        print('1. Вручную')
                        print('2. Автоматически')
                        print('3. Назад')
                        second_choice = int(input('Выберите число от 1 до 3: '))
                        array = create_array(user_height, user_width, second_choice)
                        print('Массив создан!')
                    except ValueError:
                        print('Введите число!')
            elif choice == 3:
                if len(array) > 0:
                    print('Ваш массив: ')
                    print_array(array)
                else:
                    print('Вы еще не создали массив!')
            elif choice == 4:
                if len(array) > 0:
                    flag2 = True
                    while flag2:
                        print('На выбор есть следующие функции:')
                        print('1. Изменить все элементы массива на их квадраты')
                        print('2. Посчитать сумму каждой строки и столбца')
                        print('3. Посчитать кол-во отрицательных элементов'
                              ' ниже главной диагонали')
                        print('4. Подсчет максимальной суммы столбца')
                        print('5. Удаление столбца с максимальным элементом')
                        print('6. Возврат в меню')
                        try:
                            choice = int(input('Введите число от 1 до 6: '))
                            if choice == 1:
                                print_array(replace_square(array))
                            elif choice == 2:
                                summ_of_elements(array)
                            elif choice == 3:
                                print(f'Кол-во элементов: {elements_below_diagonal(array)}')
                            elif choice == 4:
                                print(msx_sum_column(array))
                            elif choice == 5:
                                delete_column_with_max(array)
                                print('Ваш массив после удаления: ')
                                print_array(array)
                            elif choice == 6:
                                print('Возврат...')
                                flag2 = False
                            else:
                                print('Такого выбора нет!')
                        except ValueError:
                            print('Введите число!')
                else:
                    print('Массив еще не создан!')
            elif choice == 5:
                print('До свидания!')
                flag = False
            else:
                print('Введите предложенное число!')
        except ValueError:
            print('Введено не число!')


def replace_square(array):
    """Функция к заданию 2: элементы квадраты"""

    array_with_square = []
    height_array = len(array)
    width_array = len(array[0])

    for line in range(height_array):
        array_with_square.append([number for number in range(width_array)])

    for line in range(height_array):
        for index in range(len(array[line])):
            array_with_square[line][index] = array[line][index] ** 2
    return array_with_square


def summ_of_elements(array):
    """Функция к заданию 6: сумма строк и столбцов"""

    height_array = len(array)
    width_array = len(array[0])
    column = []
    for line in range(height_array):
        print(f'Сумма элемнтов {line + 1} строки: {sum(array[line])}')

    for index in range(width_array):
        column.append([])

    for line in range(height_array):
        for index in range(width_array):
            column[index].append(array[line][index])

    for index in range(len(column)):
        print(f'Сумма {index + 1} столбца: {sum(column[index])}')


def elements_below_diagonal(array):
    """Функция по подсчету отрицательных
    элементов ниже главное диагонали"""

    height_array = len(array)
    width_array = len(array[0])
    count = 0

    for line in range(height_array):
        for index in range(width_array):
            if line > index and array[line][index] < 0:
                count += 1
    return count


def msx_sum_column(array):
    """Функция по подсчету м
    аксимальной суммы столбца"""

    height_array = len(array)
    width_array = len(array[0])
    column = []
    for index in range(width_array):
        column.append([])

    for line in range(height_array):
        for index in range(width_array):
            column[index].append(array[line][index])

    maximum = 0

    for summ in column:
        if sum(summ) > maximum:
            maximum = sum(summ)
    return maximum


def delete_column_with_max(array):
    """Функция удаления столбца,
     в котором находится максимальный элемент"""

    height_array = len(array)
    width_array = len(array[0])

    max_val = array[0][0]
    index_max = 0

    for line in range(height_array):
        for index in range(width_array):
            if array[line][index] > max_val:
                max_val = array[line][index]
                index_max = index

    for line in range(height_array):
        array[line] = array[line][0:index_max] + array[line][index_max + 1:]
    return max_val, array

main()
