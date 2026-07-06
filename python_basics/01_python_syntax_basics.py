#Strings basics
# Single line strings
print("Water; there is not a drop of water there! Were Niagara but a cataract of sand, would you travel your thousand miles to see it?")
print("My dog is known as Dexter.")
print("My name is Tejal.")
#Adding strings
print("Hello " + "Tejal!")
float_1 = 0.25
float_2 = 40.0
product = str(float_1 * float_2)
big_string = "The product was " + product
print(big_string)
# Multi line strings
haiku = """The old pond,
A frog jumps in:
Plop!"""

#Variables
todays_date = "20 June 2026"
print("Today's date is " + todays_date + ".")
cucumbers = 3
price_per_cucumber = 3.25
total_cost = cucumbers * price_per_cucumber
print(total_cost)

#Some math
addition = 12345 + 91717
print(addition)
subtraction = 981 - 312
print(subtraction)
multiplication = 38 * 802
print(multiplication)
division = 540 / 45
print(division)
combinations = 129 * 1345 + 120 / 6 - 12
print(combinations)
remainder = 1398 % 11
print(remainder)

#Updating variables
january_to_june_rainfall = 1.93 + 0.71 + 3.53 + 3.41 + 3.69 + 4.50
annual_rainfall = january_to_june_rainfall

july_rainfall = 1.05
annual_rainfall += july_rainfall

august_rainfall = 4.91
annual_rainfall += august_rainfall

september_rainfall = 5.16
october_rainfall = 7.20
november_rainfall = 5.06
december_rainfall = 4.06
annual_rainfall += september_rainfall + october_rainfall + november_rainfall + december_rainfall

#Combining Strings and Integers
skill_completed = "Python Syntax"
exercises_completed = 13
points_per_exercise = 5
point_total = 100
point_total = point_total + exercises_completed * points_per_exercise
print("I got " + str(point_total) + " points!")

#Tip calculator
meal = 44.50
tax = 6.75 / 100
tip = 15.0 / 100
meal = meal + meal * tax
total = meal + meal * tip
print(total)