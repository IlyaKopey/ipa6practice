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
                array[line][index] = randint(1,50)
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
                print('На выбор есть следующие функции:'
                      '1. Изменить все элементы массива на их квадраты'
                      '2. Посчитать сумму каждой строки и столбца'
                      '3. Посчитать кол-во отрицательных элементов'
                      'ниже главной диагонали'
                      '4. Подсчет максимальной суммы столбца')
            elif choice == 5:
                print('До-свидания!')
                flag = False
            else:
                print('Введите предложенное число!')
        except ValueError:
            print('Введено не число!')

# main()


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
    print_array(array_with_square)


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
    print(count)


def msx_sum_column(array):
    """Максимальной суммы столбца"""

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
    """Функция удаления столбца с максимальной
    суммой"""

    height_array = len(array)
    width_array = len(array[0])
    column = []
    for index in range(width_array):
        column.append([])
    for line in range(height_array):
        for index in range(width_array):
            column[index].append(array[line][index])
    list_of_sum = []
    for index, summ in enumerate(column):
        list_of_sum.append([sum(summ),index])
    max_sum, index_max = max(list_of_sum)
    for line in range(height_array):
            array[line] = array[line][0:index_max] + array[line][index_max + 1:]
    return (max_sum, array)
