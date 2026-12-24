
# Weekday Finder Project


import calendar


day, month, year = map(int, input("Enter date (DD MM YYYY): ").split())


if calendar.isleap(year) or year > 0:
    try:
        
        weekday = calendar.day_name[
            calendar.weekday(year, month, day)
        ]

       
        print("Weekday:", weekday.upper())

    except ValueError:
        print("Invalid date! Please enter a valid date.")

else:
    print("Invalid year!")
