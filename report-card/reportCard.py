# This is my first actual py project

import time
import random
from random import choice

grades=['A', 'B', 'C', 'D', 'F'] # all possible grades
print("Enter name:")
name=input()
time.sleep(1)
print("")
print(f"This is {name}'s report card")
time.sleep(1)

# grades
print("---------------------------------------------")
subjects = ["Math", "English", "Grammar", "Major", "I.T.", "P.E.", "History of Arts", "Science", "Geography", "History", "Behavior"]

f_count = 0
behaivor_grade = ""
abc = random.randint(0, 302)

for subject in subjects:
    grade = random.choice(grades)
    print(f"{subject}: {grade}")
    
    if grade == 'F':
        f_count += 1
        
    if subject == "Behavior":
      behavior_grade = grade
print(f"Absence hours: {abc}")
print("---------------------------------------------")
print("")

# Checks how many F's you have, your behavior and your absences
if abc >= 248:
  print("Result: Failed (Lacking presence)")
elif f_count >= 2:
  print("Result: Failed (Lacking grades)")
elif behavior_grade == "F":
  print("Result: Failed (Lacking behavior)")
else:
  print("Result: Passed")

