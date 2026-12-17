answer1 = input("Do you want to eat or drink?   ")
if answer1 == "eat":
    answer2 = input ("do you want to go to McDonalds or Chipotle?    ")
    if answer2 == "Chipotle":
        answer3 = input ("do you want to get a burrito or a bowl?   ") 
        if answer3 == "bowl":
            print("you have to poo")
        elif answer3 ==  "burrito":
            print ("you cant finish it")
        else:
            print ("BURRITO OR BOWL!!!!!!!!")
    elif answer2 == "McDonalds":
        answer3 = input ("do you want to get Fries, a Happy Meal or a Burger?   ")
        if answer3 == "Fries":
            print ("you threw up")
        elif answer3 == "Happy Meal":
            print ("you get sick")
        elif answer3 == "Burger":
            print ("get out broo")
    else:
        print ("than u can starve")
elif answer1 == "drink":
    answer2 = input ("do you want to go to Boba or Starbucks?   ")
    if answer2 == "Starbucks": 
        answer3 = input ("do you want Chai or Lemonade?   ")
        if answer3 == "Lemonade":
            print ("you have to go pee")
        elif answer3 == "Chai":
            print ("You enjoy it outside")
    elif answer2 == "Boba":
        answer3 = input ("do you want Milk Tea or Matcha?   ")
        if answer3 == "Matcha":
            print ("you become green")
        elif answer3 == "Milk Tea":
            print ("you puke")
    else:
        print ("than thirst to death bro")
else:
    print ("EAT OR DRINK!!!!!!!!!!!!!!!!")    
