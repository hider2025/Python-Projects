# Age Calculator

A personal Python project that calculates the approximate time elapsed since a user's birth date in the Solar Hijri calendar.

## How to run

Run the program with Python:

```bash
python age_calculator.py
```

## How to use

1. Enter your birth year.
2. Enter your birth month.
3. Enter your birth day.
4. Enter `0` as the year to exit.

The program checks the entered year, month, and day ranges and asks again when the input is invalid.

## Current limitations

- The reference date is currently fixed at **1405/09/09**.
- The calculation uses a simplified model in which every month is treated as 30 days and every year as 360 days.
- It does not yet account for the actual Solar Hijri calendar month lengths or leap years.

This is an independent practice project and is not part of the Harvard CS50P coursework.
