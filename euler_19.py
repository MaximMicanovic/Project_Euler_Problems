year = 1900
sunday_counter = 0
#From 0-6 seven days
day_in_week = 0

month_length = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

#If divisible by 100 it's not a leap year
#Unless divisible by 400

#Else if divisible by 4 february has 29 days

#Just doing the first year to set the date straight
for month in month_length:
    for day in range(month):
        if(day_in_week == 6):
            day_in_week = 0
        else:
            day_in_week += 1
year += 1

#Here I'm calculating the days for the
for i in range(100):
    for j, month in enumerate(month_length):
        if(j == 1):
            if(year % 4 == 0 and year % 100 != 0):
                month += 1
            elif(year % 400 == 0):
                month += 1

        for day in range(month):
            if(day_in_week == 6):
                day_in_week = 0
                if(day == 0):
                    sunday_counter += 1
            else:
                day_in_week += 1
    print("Year: ", year, " sunday_counter: ", sunday_counter)
    year += 1


print(sunday_counter)
#How many sundays from 1901 1 Jan to 2000 31 Dec
