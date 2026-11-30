import random

elever =["Ali", "Kevin", "Amir", "Nastja", "Henrik", "Leo", "Leon", "Joan", "Salman", "Abdulaziz", "Gabriel", 
         "Steinar", "Ella", "Anastasiia", "Usman"]

gruppestr = 2
def random_grouping(elever, gruppestr):
    random.shuffle(elever)
    grupper = []
    for i in range(0, len(elever), gruppestr):
        grupper.append(elever[i:i + gruppestr])
    return grupper

print(random_grouping(elever, gruppestr))