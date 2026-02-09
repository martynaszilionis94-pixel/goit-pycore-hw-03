from __future__ import annotations

from datetime import datetime, date, timedelta
import random
import re
from typing import List, Dict


# =========================
# Task 1
# =========================
def get_days_from_today(date_str: str) -> int:
    """
    Returns the number of days between the given date (YYYY-MM-DD) and today.
    If the given date is in the future, result is negative.
    Only dates are considered (time is ignored).
    """
    try:
        given_date = datetime.strptime(date_str, "%Y-%m-%d").date()
    except (TypeError, ValueError):
        # Wrong type or format
        raise ValueError("date must be a string in format 'YYYY-MM-DD'")

    today = datetime.today().date()
    return (today - given_date).days


# =========================
# Task 2
# =========================
def get_numbers_ticket(min: int, max: int, quantity: int) -> List[int]:
    """
    Generates a sorted list of unique random numbers in [min, max] of length quantity.
    Returns [] if params are invalid.
    Constraints:
      - min >= 1
      - max <= 1000
      - quantity must fit into range size
    """
    # Validate types and bounds
    if not all(isinstance(x, int) for x in (min, max, quantity)):
        return []
    if min < 1 or max > 1000 or min > max:
        return []
    if quantity < 1 or quantity > (max - min + 1):
        return []

    numbers = random.sample(range(min, max + 1), k=quantity)
    return sorted(numbers)


# =========================
# Task 3
# =========================
def normalize_phone(phone_number: str) -> str:
    """
    Normalizes Ukrainian phone numbers:
    - removes all chars except digits and leading '+'
    - ensures country code:
        * if starts with '+': keep '+'
        * if starts with '380': add '+'
        * otherwise add '+38'
    Returns normalized string like '+380XXXXXXXXX'
    """
    if not isinstance(phone_number, str):
        raise ValueError("phone_number must be a string")

    # Remove everything except digits and '+'
    cleaned = re.sub(r"[^\d+]", "", phone_number.strip())

    # Keep '+' only if it's the first character, remove any others
    if cleaned.startswith("+"):
        cleaned = "+" + re.sub(r"\D", "", cleaned[1:])
    else:
        cleaned = re.sub(r"\D", "", cleaned)

    if cleaned.startswith("+"):
        return cleaned

    # No '+' at this point => digits only
    if cleaned.startswith("380"):
        return "+" + cleaned

    return "+38" + cleaned


# =========================
# Task 4
# =========================
def get_upcoming_birthdays(users: List[Dict[str, str]]) -> List[Dict[str, str]]:
    """
    Returns list of upcoming birthdays for next 7 days including today.
    Input: users = [{"name": str, "birthday": "YYYY.MM.DD"}, ...]
    Output: [{"name": str, "congratulation_date": "YYYY.MM.DD"}, ...]
    If birthday falls on Sat/Sun, congratulation_date shifts to next Monday.
    """
    today = datetime.today().date()
    end_date = today + timedelta(days=7)

    result: List[Dict[str, str]] = []

    for user in users:
        try:
            name = user["name"]
            bday = datetime.strptime(user["birthday"], "%Y.%m.%d").date()
        except (KeyError, TypeError, ValueError):
            # Skip invalid entries
            continue

        # Birthday date in current year
        birthday_this_year = date(today.year, bday.month, bday.day)

        # If already passed this year, use next year
        if birthday_this_year < today:
            birthday_this_year = date(today.year + 1, bday.month, bday.day)

        # Check if within [today, today+7]
        if not (today <= birthday_this_year <= end_date):
            continue

        congratulation_date = birthday_this_year

        # перенос з вихідних на понеділок
        weekday = congratulation_date.weekday()  # Mon=0 ... Sun=6
        if weekday == 5:  # Saturday
            congratulation_date += timedelta(days=2)
        elif weekday == 6:  # Sunday
            congratulation_date += timedelta(days=1)

        result.append(
            {
                "name": name,
                "congratulation_date": congratulation_date.strftime("%Y.%m.%d"),
            }
        )

    return result


# =========================
# Quick self-test (optional)
# =========================
if __name__ == "__main__":
    print("Task 1:", get_days_from_today("2020-10-09"))

    print("Task 2:", get_numbers_ticket(1, 49, 6))

    raw_numbers = [
        "067\t123 4567",
        "(095) 234-5678\n",
        "+380 44 123 4567",
        "380501234567",
        "    +38(050)123-32-34",
        "     0503451234",
        "(050)8889900",
        "38050-111-22-22",
        "38050 111 22 11   ",
    ]
    print("Task 3:", [normalize_phone(n) for n in raw_numbers])

    users = [
        {"name": "John Doe", "birthday": "1985.01.23"},
        {"name": "Jane Smith", "birthday": "1990.01.27"},
    ]
    print("Task 4:", get_upcoming_birthdays(users))
