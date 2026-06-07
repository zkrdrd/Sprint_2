"""Напиши класс EmployeeSalary. Он рассчитывает почасовую заработную плату сотрудников за неделю.
С помощью переменной hourly_payment установи почасовой уровень оплаты, равный 400.
Проинициализируй атрибуты name, hours, rest_days, email через конструктор.
Добавь метод класса get_hours(). Если значение hours неизвестно, метод рассчитывает часы, исходя из количества выходных — rest_days. Формула для этого случая такая: (7 - rest_days) * 8.
Добавь метод класса get_email(). Если значение email неизвестно, метод генерирует его так: f"{name}@email.com".
Добавь метод класса set_hourly_payment(). Он меняет значение переменной hourly_payment.
Добавь метод расчёта заработной платы salary(). Формула расчёта такая: hours * hourly_payment.
Прекод:
class EmployeeSalary:

    ... # напиши свой код здесь
"""


class EmployeeSalary:

    hourly_payment = 400

    def __init__(self, name: str, rest_days: int, hours: int = None, email: str = None):
        self.name = name
        self.hours = hours
        self.rest_days = rest_days
        self.email = email

    @classmethod
    def get_hours(
        cls, name: str, rest_days: int, hours: int = None, email: str = None
    ) -> "EmployeeSalary":
        """Расчет рабочих чалов

        Args:
            name (str): Имя.
            rest_days (int): Дни отдыха.
            hours (int, optional): Часы. Defaults to None.
            email (str, optional): Адрес электронной почты . Defaults to None.

        Returns:
            EmployeeSalary: класс.
        """
        if hours is None:
            hours = (7 - rest_days) * 8
        return cls(name, rest_days, hours, email)

    @classmethod
    def get_email(
        cls, name: str, rest_days: int, hours: int = None, email: str = None
    ) -> "EmployeeSalary":
        """Получение адреса электронной почты

        Args:
            name (str): Имя.
            rest_days (int): Дни отдыха.
            hours (int, optional): Часы. Defaults to None.
            email (str, optional): Адрес электронной почты . Defaults to None.

        Returns:
            EmployeeSalary: класс.
        """

        if email is None:
            email = f"{name}@email.com"
        return cls(name, rest_days, hours, email)

    @classmethod
    def set_hourly_payment(cls, value: int):
        """Устанавливает значение переменной hourly_payment

        Args:
            value (int): новое значение
        """
        cls.hourly_payment = value

    def salary(self) -> int:
        """Расчет заработной платы

        Returns:
            int: заработная плата
        """
        return self.hours * self.hourly_payment

