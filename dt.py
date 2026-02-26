# Write Python code to print today’s date in the format YYYY-MM-DD.

# How do you get the current time only (HH:MM:SS)?

# Given a date string "2025-05-10", convert it into a Python datetime object.

# Calculate how many days left until your next birthday (you pick any date).

# Add 30 days to today’s date. Which function do you use?

# Python's datetime module handles date, time, and time difference

from datetime import datetime, date, time, timedelta

print(date.today())

print(datetime.now())

print(datetime.strptime("2025-05-10", "%Y-%m-%d"))