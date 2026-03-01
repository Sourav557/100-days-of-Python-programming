print("Welcome to the treasure Island.\nYour mission is to find the treasure")
choose_one = input("""You are at a cross road. Where do you want to go? Type "left" or "right": """)
if choose_one =="left":
    choose_two=input("""You have come to a lake. There is an island in the middle of the lake.\nType "swim" to swim across and "wait" for the boat to arrived:""").lower()
    if choose_two =="wait":
        choose_three=input("""You arrived at the island unharmed. There is a house with 3 doors : "red", "yellow", "blue": """).lower()
        if choose_three=="red":
            print("You step in the room of fire. You died!!. Game over")
        elif choose_three=="yellow":
            print("Congratulation you found the treasure")
        elif choose_three=="blue":
            print("You step into the room of ice. You are freezed to death. Game over")
        else:
            print("Please enter the correct word.")
    elif choose_two=="swim":
        print("You are etan by a crocodile. Game Over.")
elif choose_one=="right":
    print("You fell in a hole Game Over.")
else:
    print("Please enter the correct word.")



