"""Entry point for generating ticket reports."""

from collections import Counter
from datetime import date, datetime
from typing import Iterable, Union


def print_busiest_days(ticket_dates: Iterable[Union[date, datetime]]) -> None:
    """Print up to three dates with the highest ticket counts."""
    days = (
        ticket_date.date() if isinstance(ticket_date, datetime) else ticket_date
        for ticket_date in ticket_dates
    )
    for day, ticket_count in Counter(days).most_common(3):
        print(f"{day.isoformat()}: {ticket_count} tickets")


def main() -> None:
    """Run the ticket report generator."""
    print("Ticket report generator")


if __name__ == "__main__":
    main()
# great code!
#let's continue