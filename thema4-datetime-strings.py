from datetime import datetime, timedelta
import re


def get_days_from_today(date: str) -> int | str:
    """
    Returns the number of days from today to the given date.

    Args:
        date (string): The target date. Format: "YYYY-MM-DD"

    Returns:
        int|str: Number of days from today to the given date or negative if the date is in the future.

    Exceptions:
        Returns "Invalid date format" if the date format is incorrect.
    
    """ 
    try:
        date_in_datetime = datetime.strptime(date, "%Y-%m-%d")
    except ValueError:
        return "Invalid date format"
    today = datetime.today()
    delta = today - date_in_datetime

    return delta.days


def get_numbers_ticket(min, max, quantity) -> list | str:
    """
    Returns a list of unique random numbers within a specified range.

    Args:
        min (int): Minimum number in the range.
        max (int): Maximum number in the range.
        quantity (int): Number of unique random numbers to generate.

    Returns:
        list: List of unique random numbers.
    """
    import random

    if quantity > (max - min + 1):
        return "Quantity exceeds the range of unique numbers available."

    tickets = random.sample(range(min, max + 1), quantity)
    tickets.sort()
    return tickets

def normalize_phone_number(phone_number: str) -> str:
    """
    Normalizes a phone number by removing spaces, dashes, and parentheses.
    Examples: 
        "(023) 456-7890"  -> "380234567890"
        "     0503451234" -> "380503451234"
        "38050-111-22-22" -> "380501112222"
    Args:
        phone_number (string): The phone number to normalize.
    Returns:
        string: The normalized phone number.
    """    
    s = phone_number.strip()
    # remove literal escape sequences like \t, \n, \r
    s = re.sub(r"\\[tnr]", "", s)
    # remove whitespace, dashes, parentheses, slashes and backslashes
    s = re.sub(r"[\s\-\(\)\\/]+", "", s)
    # prefix rules
    s = re.sub(r"^0", r"+38\g<0>", s)
    s = re.sub(r"^(?!\+)", r"+", s)

    return s
    

def get_upcoming_birthdays(birthdays: dict) -> list:
    """
    Returns a list of names with upcoming birthdays within the next 30 days.

    Args:
        birthdays (dict): A dictionary with names as keys and birthday dates (in "YYYY.MM.DD" format) as values.

    Returns:
        list: Dict of names with congratulation dates in format YYYY.MM.DD within the next seven days.
        if upcoming birthday is at the weekend, the congratulation date is moved to the next Monday.
    """
    today = datetime.today()
    upcoming_birthdays = []

    for name, birthday_str in birthdays.items():
        birthday_date = datetime.strptime(birthday_str, "%Y.%m.%d")
        birthday_this_year = birthday_date.replace(year=today.year)

        if 0 <= (birthday_this_year - today).days <= 30:
            congratulation_date = birthday_this_year
            if congratulation_date.weekday() == 5:  # Saturday
                congratulation_date += timedelta(days=2)
            elif congratulation_date.weekday() == 6:  # Sunday
                congratulation_date += timedelta(days=1)

            upcoming_birthdays.append({'name': name, 'congratulation_date': congratulation_date.strftime("%Y.%m.%d")})

    return upcoming_birthdays
    

    

print(get_days_from_today("2023-01-01"))  # Example usage
print(get_days_from_today("2026-01-01"))  # Example usage
print(get_days_from_today("2023-13-01"))  # Example usage with invalid date

print(get_numbers_ticket(1, 49, 6))  # Example usage

phones_to_normalize = [
    "067\\t123 4567",
    "(095) 234-5678\\n",
    "+380 44 123 4567",
    "380501234567",
    "    +38(050)123-32-34",
    "     0503451234",
    "(050)8889900",
    "38050-111-22-22",
    "38050 111 22 11   ",
    "+31050 111 22 11   ",
]

for phone in phones_to_normalize:
    print(normalize_phone_number(phone))  # Example usage

users = [
    {"name": "John Doe", "birthday": "1985.11.24"},
    {"name": "Jane Smith", "birthday": "1990.10.25"}
]

print(get_upcoming_birthdays({user["name"]: user["birthday"] for user in users}))  # Example usage

