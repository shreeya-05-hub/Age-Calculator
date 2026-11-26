def get_zodiac(day, month):
  if (month == 3 and day >= 21) or (month == 4 and day <= 19):
    print("Zodiac: Aries")
  elif (month == 4 and day >= 20) or (month == 5 and day <= 20):
    print("Zodiac: Taurus")
  elif (month == 5 and day >= 21) or (month == 6 and day <= 20):
    print("Zodiac: Gemini")
  elif (month == 6 and day >= 21) or (month == 7 and day <= 22):
    print("Zodiac: Cancer")
  elif (month == 7 and day >= 23) or (month == 8 and day <= 22):
    print("Zodiac: Leo")
  elif (month == 8 and day >= 23) or (month == 9 and day <= 22):
    print("Zodiac: Virgo")
  elif (month == 9 and day >= 23) or (month == 10 and day <= 22):
    print("Zodiac: Libra")
  elif (month == 10 and day >= 23) or (month == 11 and day <= 21):
    print("Zodiac: Scorpio")
  elif (month == 11 and day >= 22) or (month == 12 and day <= 21):
    print("Zodiac: Sagittarius")
  elif (month == 12 and day >= 22) or (month == 1 and day <= 19):
    print("Zodiac: Capricorn")
  elif (month == 1 and day >= 20) or (month == 2 and day <= 18):
    print("Zodiac: Aquarius")
  else:
    print("Zodiac: Pisces")


print("Age and Zodiac Calculator")
d = int(input("Enter birth day: "))
m = int(input("Enter birth month: "))
y = int(input("Enter birth year: "))

curr_d = 26
curr_m = 11
curr_y = 2026

years = curr_y - y
months = curr_m - m
days = curr_d - d

if days < 0:
  days += 30
  months -= 1

if months < 0:
  months += 12
  years -= 1

print(f"Age: {years} years, {months} months, {days} days")
get_zodiac(d, m)
