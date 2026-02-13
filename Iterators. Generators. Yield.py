# Первое задание


class FlatIterator:
    # Создаем наш плоский итератор для списка списков
    def __init__(self, list_of_list):
        # Сохраняем список списков в переменную
        self.list_of_list = list_of_list
        # Индекс текущего списка (0 - первый список, 1 - второй и т.д.)
        self.list_idx = 0
        # Индекс элемента внутри текущего списка
        self.elem_idx = 0

    def __iter__(self):
        # Это нужно для повторного использования итератора
        # Сбрасываем индексы в начало
        self.list_idx = 0
        self.elem_idx = 0
        # Возвращаем себя (обязательно для итератора)
        return self

    def __next__(self):
        # Пока не прошли все списки
        while self.list_idx < len(self.list_of_list):
            # Проверяем, есть ли еще элементы в текущем списке
            if self.elem_idx < len(self.list_of_list[self.list_idx]):
                # Берем текущий элемент
                item = self.list_of_list[self.list_idx][self.elem_idx]
                # Сдвигаем индекс элемента на 1
                self.elem_idx += 1
                # Возвращаем найденный элемент
                return item
            else:
                # Текущий список закончился, переходим к следующему
                self.list_idx += 1
                # Сбрасываем индекс элемента для нового списка
                self.elem_idx = 0

        # Если дошли сюда - все элементы закончились
        raise StopIteration  # Это говорит Python "итерация закончена"


# Тестовая функция
def test_1():
    # Создаем список списков для проверки
    list_of_lists_1 = [
        ['a', 'b', 'c'],  # Первый список
        ['d', 'e', 'f', 'h', False],  # Второй список с разными типами
        [1, 2, None]  # Третий список
    ]

    # Проверяем итератор по одному элементу с помощью zip
    for flat_iterator_item, check_item in zip(
            FlatIterator(list_of_lists_1),
            ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None]
    ):
        # Если элементы не совпадают - тест упадет
        assert flat_iterator_item == check_item

    # Проверяем, что list() тоже работает правильно
    assert list(FlatIterator(list_of_lists_1)) == ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None]


# Запускаем тест
if __name__ == '__main__':
    test_1()
    print("Все тесты прошли! 🎉")






# Второе задание

import types


def flat_generator(list_of_lists):
    """
    Генератор, который превращает список списков в плоскую последовательность
    Например: [['a', 'b'], ['c']] -> 'a', 'b', 'c'
    """

    # Проходим по каждому вложенному списку (0 - первый список, 1 - второй...)
    for inner_list in list_of_lists:
        # Проходим по каждому элементу внутри текущего вложенного списка
        for item in inner_list:
            # yield "отдает" элемент и останавливается до следующего вызова
            yield item
            # После yield генератор запомнит, где остановился


def test_2():
    # Создаем тестовый список списков
    list_of_lists_1 = [
        ['a', 'b', 'c'],  # Первый список
        ['d', 'e', 'f', 'h', False],  # Второй список (разные типы данных!)
        [1, 2, None]  # Третий список
    ]

    # Проверяем первый элемент за первым, второй за вторым...
    for flat_iterator_item, check_item in zip(
            flat_generator(list_of_lists_1),
            ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None]
    ):
        assert flat_iterator_item == check_item

    # Проверяем, что list() работает с нашим генератором
    assert list(flat_generator(list_of_lists_1)) == ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None]

    # Проверяем, что функция действительно возвращает генератор
    assert isinstance(flat_generator(list_of_lists_1), types.GeneratorType)


# Запускаем все тесты
if __name__ == '__main__':
    test_2()
    print("🎉 Все тесты генератора прошли успешно!")
