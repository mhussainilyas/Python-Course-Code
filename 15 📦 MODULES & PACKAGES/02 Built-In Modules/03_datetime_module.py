import datetime

# 1. Current Date and Time
now = datetime.datetime.now()
print("Current Date and Time:", now)

# 2. Current Date
today = datetime.date.today()
print("Today's Date:", today)

# 3. Current Time
current_time = datetime.datetime.now().time()
print("Current Time:", current_time)

# 4. Create Custom Date
my_date = datetime.date(2026, 12, 25)
print("Custom Date:", my_date)

# 5. Create Custom Time
my_time = datetime.time(10, 30, 45)
print("Custom Time:", my_time)

# 6. Create Custom Date and Time
my_datetime = datetime.datetime(2026, 12, 25, 10, 30, 45)
print("Custom DateTime:", my_datetime)

# 7. Date Properties
print("Year:", today.year)
print("Month:", today.month)
print("Day:", today.day)

# 8. Time Properties
print("Hour:", now.hour)
print("Minute:", now.minute)
print("Second:", now.second)
print("Microsecond:", now.microsecond)

# 9. Weekday()
print("Weekday:", today.weekday())

# 10. Isoweekday()
print("ISO Weekday:", today.isoweekday())

# 11. Strftime()
print("Formatted Date:", now.strftime("%d-%m-%Y"))
print("Formatted Time:", now.strftime("%H:%M:%S"))

# 12. Strptime()
date_string = "25-12-2026"
converted_date = datetime.datetime.strptime(date_string, "%d-%m-%Y")
print("String to Date:", converted_date)

# 13. Timedelta()
difference = datetime.timedelta(days=10)
future_date = today + difference
print("Date After 10 Days:", future_date)

# 14. Replace()
new_date = today.replace(year=2027)
print("Replaced Year:", new_date)

# 15. Timestamp()
print("Timestamp:", now.timestamp())

# 16. Fromtimestamp()
timestamp_date = datetime.datetime.fromtimestamp(now.timestamp())
print("From Timestamp:", timestamp_date)

# 17. Date Arithmetic
yesterday = today - datetime.timedelta(days=1)
tomorrow = today + datetime.timedelta(days=1)

print("Yesterday:", yesterday)
print("Tomorrow:", tomorrow)

# 18. Date Difference
date1 = datetime.date(2026, 12, 25)
date2 = datetime.date(2026, 12, 12)

print("Date Difference:", date1 - date2)

# 19. Ctime()
print("Readable Date:", now.ctime())

# 20. Isoformat()
print("ISO Format:", now.isoformat())