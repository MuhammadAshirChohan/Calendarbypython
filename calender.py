import calendar

print("="*40)
print("         📅 Simple Calendar App")
print("="*40)

year = int(input("Enter year: "))
month = int(input("Enter month (1-12): "))

print("\n" + "-"*40)
print(calendar.month(year, month))
print("-"*40)

print('This is calendar made by Aashir')