import pytest

from task_4 import EmployeeSalary


@pytest.mark.parametrize(
    "name_test, rest_days_test, hours_test, email_test, hourly_payment_test, "
    "name_expected, rest_days_expected, hours_expected, email_expected, salary_expected",
    [
        ("Name", 1, None, None, 400, 
         "Name", 1, 48, "Name@email.com", 19200),
        ("root", 2, 30, None, 300, 
         "root", 2, 30, "root@email.com", 9000),
        ("toor", 3, None, "toor@toor.toor", 200, 
         "toor", 3, 32, "toor@toor.toor", 6400),
        ("user", 4, 50, "user@user.user", 100, 
         "user", 4, 50, "user@user.user", 5000),
    ],
)
def test_EmployeeSalary(
    name_test,
    rest_days_test,
    hours_test,
    email_test,
    hourly_payment_test,
    name_expected,
    rest_days_expected,
    hours_expected,
    email_expected,
    salary_expected,
):
    salary = EmployeeSalary(name_test, rest_days_test, hours_test, email_test)
    salary.set_hourly_payment(hourly_payment_test)

    if hours_test is None:
        salary = salary.get_hours(salary.name, salary.rest_days, salary.hours,salary.email)

    if email_test is None:
        salary = salary.get_email(salary.name, salary.rest_days, salary.hours,salary.email)

    assert salary.name == name_expected
    assert salary.rest_days == rest_days_expected
    assert salary.hours == hours_expected
    assert salary.email == email_expected
    assert salary.hourly_payment == hourly_payment_test
    assert salary.salary() == salary_expected
