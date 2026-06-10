"""Создай класс Movies:
проинициализируй в нём пустой список self.movies через конструктор;
добавь метод add_movie(). Он будет принимать параметр movie и добавлять его в конец списка self.movies.
Создай два дочерних класса — Comedy и Drama. Они наследуют метод add_movie(). Метод этих классов должен принимать параметр movie и добавлять его в конец списка self.movies. Затем возвращать записи вида Комедии: '[]' и Драмы: '[]' соответственно.
Вызови метод add_movie() для объекта Comedy(). Входной параметр — 'Большой куш'. Выведи на экран результат.
Вызови метод add_movie() для объекта Drama(). Входной параметр — 'Оружейный барон'. Выведи на экран результат.
Прекод:
class Movies:
    ...
... # напиши свой код здесь"""


class Movie:
    """Класс Кино"""

    def __init__(self):
        self.movies = []

    def add_movie(self, movie: str):
        """Добавление фильма в список

        Args:
            movie (str): фильм
        """
        self.movies.append(movie)


class Comedy(Movie):
    """Класс жанра Комедии"""

    def add_movie(self, movie):
        super().add_movie(movie)
        return f"Комедия {self.movies}"


class Drama(Movie):
    """Класс жанра Драма"""

    def add_movie(self, movie):
        super().add_movie(movie)
        return f"Драма {self.movies}"


print(Comedy().add_movie("Большой куш"))
print(Drama().add_movie("Оружейный барон"))
