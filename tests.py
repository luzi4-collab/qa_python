from main import BooksCollector
import pytest

# класс TestBooksCollector объединяет набор тестов, которыми мы покрываем наше приложение BooksCollector
# обязательно указывать префикс Test
class TestBooksCollector:

    # пример теста:
    # обязательно указывать префикс test_
    # дальше идет название метода, который тестируем add_new_book_
    # затем, что тестируем add_two_books - добавление двух книг
    def test_add_new_book_add_two_books(self):
        # создаем экземпляр (объект) класса BooksCollector
        collector = BooksCollector()

        # добавляем две книги
        collector.add_new_book('Гордость и предубеждение и зомби')
        collector.add_new_book('Что делать, если ваш кот хочет вас убить')

        # проверяем, что добавилось именно две
        # словарь books_rating, который нам возвращает метод get_books_rating, имеет длину 2
        assert len(collector.get_books_genre()) == 2

    # напиши свои тесты ниже
    # чтобы тесты были независимыми в каждом из них создавай отдельный экземпляр класса BooksCollector()

# отдельный класс на позитивные проверки

class TestBooksCollectorPositive:

    # 0. тест метода add_new_book
    # позитивная проверка - название книги от 1 до 40 символов включительно

    @pytest.mark.parametrize(
        'name', 
        [
            'У', 
            'Уч',
            'Учебник французского языка', 
            'Учебник французского языка. Уровень C1.',
            'Учебник французского языка Уровень C1-C2'
        ]
    )
    def test_add_new_book_name_from_one_to_forty_letters_positive(self,name):
        collector = BooksCollector()

        collector.add_new_book(name)

        assert len(collector.get_books_genre()) == 1

    # 2. тест метода set_book_genre
    # позитивная проверка: название книги добавлено в словарь, жанр из списка жанров

    @pytest.mark.parametrize('genre', ['Фантастика', 'Ужасы', 'Детективы', 'Мультфильмы', 'Комедии'])
    def test_set_book_genre_name_in_list_and_genre_in_list(self,genre):
        collector = BooksCollector()

        collector.add_new_book('Золотой жук')
        collector.set_book_genre(name='Золотой жук', genre=genre)

        assert collector.books_genre.get('Золотой жук') == genre

    # 4. тест метода get_book_genre
    # позитивная проверка: название книги есть в словаре

    def test_get_book_genre_name_in_list(self):
        collector = BooksCollector()

        collector.add_new_book('Золотой жук')
        collector.set_book_genre(name='Золотой жук', genre='Детективы')

        assert collector.get_book_genre('Золотой жук') == 'Детективы'

    # 6. тест метода get_books_with_specific_genre
    # позитивная проверка: жанр есть в списке, книга с жанром есть в словаре

    def test_get_books_with_specific_genre_genre_in_list_book_in_vocabular(self):
        collector = BooksCollector()

        collector.add_new_book('Золотой жук')
        collector.set_book_genre(name='Золотой жук', genre='Детективы')
        collector.add_new_book('Час быка')
        collector.set_book_genre(name='Час быка', genre='Фантастика')

        assert collector.get_books_with_specific_genre('Детективы') == ['Золотой жук']

    # 8. тест метода get_books_genre
    # позитивная проверка: в словаре есть книги

    def test_get_books_genre_vocabular_is_not_empty(self):
        collector = BooksCollector()

        collector.add_new_book('Золотой жук')
        collector.set_book_genre(name='Золотой жук', genre='Детективы')

        assert len(collector.get_books_genre()) == 1

    # 9. тест метода get_books_for_children
    # позитивная проверка: в словаре есть книги с жанром, разрешённом для детей

    def test_get_books_for_children_vocabular_is_not_empty_has_book_for_kids(self):
        collector = BooksCollector()

        collector.add_new_book('Золотой жук')
        collector.set_book_genre(name='Золотой жук', genre='Детективы')
        collector.add_new_book('Час быка')
        collector.set_book_genre(name='Час быка', genre='Фантастика')

        assert 'Час быка' in collector.get_books_for_children() and 'Золотой жук' not in collector.get_books_for_children()

    # 10. тест метода add_book_in_favorites
    # позитивная проверка: в словаре есть книга, в избранном нет книги

    def test_add_book_in_favorites_book_is_in_vocabular_book_is_not_in_fovorites(self):
        collector = BooksCollector()

        collector.add_new_book('Золотой жук')
        collector.add_book_in_favorites(name='Золотой жук')

        assert len(collector.favorites) == 1

    # 12. тест метода delete_book_from_favorites
    # позитивная проверка: в словаре есть книга, в избранном есть книга

    def test_delete_book_from_favorites_book_is_in_vocabular_book_is_in_fovorites(self):
        collector = BooksCollector()

        collector.add_new_book('Золотой жук')
        collector.add_book_in_favorites(name='Золотой жук')
        collector.delete_book_from_favorites(name='Золотой жук')

        assert len(collector.favorites) == 0

    # 13. тест метода get_list_of_favorites_books
    # позитивная проверка: в словаре есть книга, в избранном есть книга

    def test_get_list_of_favorites_books_book_is_in_vocabular_book_is_in_fovorites(self):
        collector = BooksCollector()

        collector.add_new_book('Золотой жук')
        collector.add_book_in_favorites(name='Золотой жук')

        assert len(collector.get_list_of_favorites_books()) == 1

# отдельный класс на негативные проверки

class TestBooksCollectorNegative:

    # 1. тест метода add_new_book
    # негативная проверка - название книги длиннее 40 символов

    @pytest.mark.parametrize(
        'name', 
        [
            'Учебник французского языка. Уровень C1-C2', 
            'Учебник французского языка. Уровень C1-C2.', 
            'Учебник французского языка. Уровень C1. Франция - Россия'
        ]
    )
    def test_add_new_book_name_more_than_forty_letters_negative(self,name):
        collector = BooksCollector()

        collector.add_new_book(name)

        assert len(collector.get_books_genre()) == 0

    # 3. тест метода set_book_genre
    # негативная проверка: название книги добавлено в словарь, жанр отсутствует в списке жанров

    def test_set_book_genre_name_in_list_and_genre_not_in_list(self):
        collector = BooksCollector()

        collector.add_new_book('Учебник французского языка. Уровень C1')
        collector.set_book_genre(name='Учебник французского языка. Уровень C1', genre='Учебник')

        assert collector.books_genre.get('Учебник французского языка. Уровень C1') == ''

    # 5. тест метода get_book_genre
    # негативная проверка: названия книги нет в словаре

    def test_get_book_genre_name_not_in_list(self):
        collector = BooksCollector()

        collector.add_new_book('Золотой жук')
        collector.set_book_genre(name='Золотой жук', genre='Детективы')

        assert collector.get_book_genre('Серебряное копытце') == None

    # 7. тест метода get_books_with_specific_genre
    # негативная проверка: жанр есть в списке, книги с жанром нет в словаре

    def test_get_books_with_specific_genre_genre_in_list_book_not_in_vocabular(self):
        collector = BooksCollector()

        collector.add_new_book('Золотой жук')
        collector.set_book_genre(name='Золотой жук', genre='Детективы')

        assert collector.get_books_with_specific_genre('Ужасы') == []

    # 11. тест метода add_book_in_favorites
    # негативная проверка: в словаре есть книга, в избранном есть книга

    def test_add_book_in_favorites_book_is_in_vocabular_book_is_in_fovorites(self):
        collector = BooksCollector()

        collector.add_new_book('Золотой жук')
        collector.add_book_in_favorites(name='Золотой жук')
        collector.add_book_in_favorites(name='Золотой жук')

        assert len(collector.favorites) == 1
