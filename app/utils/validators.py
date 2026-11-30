
from datetime import date


def parse_iso_date(value):
    """
    Convert an ISO-format date string into a Python date object.

    Expected format: YYYY-MM-DD
    """
    if isinstance(value, date):
        return value

    if not isinstance(value, str) or not value.strip():
        raise ValueError("A valid date is required!")

    try:
        return date.fromisoformat(value)
    except ValueError:
        raise ValueError("Invalid date format! Use YYYY-MM-DD.")


def validate_date_range(start_date, end_date):
    """
    Check that both dates are valid and the end date
    is not earlier than the start date.
    """
    start_date = parse_iso_date(start_date)
    end_date = parse_iso_date(end_date)

    if end_date < start_date:
        raise ValueError("End date cannot be before start date!")

    return start_date, end_date
