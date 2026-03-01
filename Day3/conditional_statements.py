print("Welcome to the rollercoaster!")
height = int(input("What is your height in cm ?"))
bill = 0

if height >= 120:
    print("You can ride the rollercoaster")
    age=int(input("What is your age ? : "))
    if age <= 12:
        bill = 5
        print("You need to pay $ 5")
    elif age <= 18:
        bill = 7
        print("You need to pay $ 7")
    elif 45 <= age <= 55:
        print("Everything is going to be okay. Have a a free ride.")
    else:
        bill = 12
        print("You need to pay $12")
    want_photo = input("Do you want to have a photo taken. Type y for yes and n for No: ")
    if want_photo == "y":
        bill+=3
    print(f"The final bill is ${bill}")
else:
    print("Sorry, you have to grow taller before you can ride")



# # Check even and odd numbers
# num = int(input("Enter any number : "))
# if num % 2 == 0 :
#     print("The number is even number")
# else:
#     print("The number is odd number")


# weight = 85
# height = 1.85
#
# bmi = weight / (height ** 2)
#
# if bmi <= 18.5:
#     print("Underweight")
# elif bmi <= 24.9:
#     print("Normal")
# else:
#     print("Overweight")


