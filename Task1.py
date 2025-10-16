import datetime

def days_until_birthday(month, day):
    today = datetime.date.today()
    current_year = today.year
    birthday = datetime.date(current_year, month, day)

    if birthday < today:
        birthday = datetime.date(current_year + 1, month, day)

    days_left = (birthday - today).days
    return days_left


def birthday_message(name, month, day):
    days = days_until_birthday(month, day)
    print(f"Hello {name}! Your birthday is in {days} days.")


birthday_message("Jason", 12, 25)
