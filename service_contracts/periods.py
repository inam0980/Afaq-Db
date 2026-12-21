"""Calendar arithmetic for contract periods. static/js/contract-form.js mirrors spread()."""

import calendar
import datetime as dt

ONE_DAY = dt.timedelta(days=1)


def add_months(day: dt.date, months: int) -> dt.date:
    """The same day `months` later, or the last day of that month if it is shorter."""
    year, month0 = divmod(day.year * 12 + day.month - 1 + months, 12)
    return dt.date(year, month0 + 1, min(day.day, calendar.monthrange(year, month0 + 1)[1]))


def period_end(start: dt.date, months: int) -> dt.date:
    """Last day of a period: 12 months from 1 January end on 31 December."""
    return add_months(start, months) - ONE_DAY


def whole_months(start: dt.date, stop: dt.date) -> int:
    """How many whole months fit from `start` up to (not including) `stop`."""
    months = (stop.year - start.year) * 12 + stop.month - start.month
    while months > 0 and add_months(start, months) > stop:
        months -= 1
    return max(months, 0)


def spread(start: dt.date, months: int, count: int) -> list[dt.date]:
    """`count` dates spread evenly over the period, the first on its first day."""
    dates = []
    for i in range(count):
        whole, rest = divmod(i * months, count)
        day = add_months(start, whole) + dt.timedelta(days=rest * 30 // count)
        dates.append(min(day, period_end(start, whole + 1)))         # never past that month of the contract
    return dates
