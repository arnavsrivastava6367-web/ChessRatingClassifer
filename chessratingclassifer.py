print("Chess Rating Classifier") # This program classifies chess players based on their rating.
print("------------------------") # Tells the user their chess rating category.


rating = int(input("what's your chess rating? ")) # Asks the user for their chess rating and converts it to an integer.

if rating <= 700:
    print("Your Level is: Beginner")
elif rating <= 1200:
    print("Your Level is: Novice") 
elif rating <= 1600:
    print("Your Level is: Intermediate")   
elif rating <= 2000:
    print("Your Level is: Advanced")
else:
    print("Your Level is: Expert")
