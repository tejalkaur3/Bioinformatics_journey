#Mad libs game (Input command)
"""
Description: Mad Libs game
Author: Tejal
"""
# The template for the story
STORY = "This morning %s woke up feeling %s. 'It is going to be a %s day!' Outside, a bunch of %ss were protesting to keep %s in stores. They began to %s to the rhythm of the %s, which made all the %ss very %s. Concerned, %s texted %s, who flew %s to %s and dropped %s in a puddle of frozen %s. %s woke up in the year %s, in a world where %ss ruled the world."
print ("Mad Libs begins")
name = input("Enter a name: ")
adjective_1 = input("Enter an adjective: ")
adjective_2 = input("Enter an adjective: ")
adjective_3 = input("Enter an adjective: ")
verb_1 = input("Enter a verb: ")
noun_1 = input("Enter a noun: ")
noun_2 = input("Enter a noun: ")
animal = input("Enter an animal: ")
food = input("Enter a food: ")
fruit = input("Enter a fruit: ")
superhero = input("Enter a superhero: ")
country = input("Enter a country: ")
dessert = input("Enter a dessert: ")
year = input("Enter a year: ")
print("STORY" % (name, adjective_1, adjective_2, animal, food, verb_1, noun_1, fruit, adjective_3, name, superhero, name, country, name, dessert, name, year, noun_2))