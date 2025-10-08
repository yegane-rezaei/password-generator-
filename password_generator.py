import random
import string


global include
include=[]
global password
password=""
def Setting():
    print("please answer the following question in order to help us create a customized password for you")
    while True:
        print("*"*20)
        global length
        length=(input("how long would you like the password to be(between 4 to 9)"))
        if not length.isnumeric():
            print("you must enter a number")
        elif 4>=int(length) :
            print("you must enter a number between 4 and 9")
        elif int(length)>=9 :
            print("you must enter a number between 4 and 9")
        else :
            length = int(length)
            break
    while True:
        print("*"*20)
        uppercase=input("do you want to include uppercase?(y for yes and n for no)")
        if uppercase == "y" or uppercase =="n":
            if uppercase == "y":
                global include
                include.append("uppercase")
            break
        else:
            print("you must choose between y or n ")
    while True:
        print("*"*20)
        lowercase=input("do you want to include lowercase?(y for yes and n for no)")
        if lowercase == "y" or lowercase =="n":
            if lowercase == "y":
                include.append("lowercase")
            break
        else:
            print("you must choose between y or n ")
    while True:
        print("*"*20)
        numbers=input("do you want to include numbers?(y for yes and n for no)")
        if numbers == "y" or numbers =="n":
            if numbers == "y":
                include.append("numbers")
            break
        else:
            print("you must choose between y or n ")
    while True:
        print("*"*20)
        space=input("do you want to include space?(y for yes and n for no)")
        if space == "y" or space =="n":
            if space == "y":
                include.append("space")
            break
        else:
            print("you must choose between y or n ")
    while True:
        print("*"*20)
        symbols=input("do you want to include symbols?(y for yes and n for no)")
        if symbols == "y" or symbols =="n":
            if symbols == "y":
                include.append("symbols")
            break
        else:
            print("you must choose between y or n ")


def Password_generator():
    print("password generator"+"*"*20)
    global x
    for x in  range(length):
        ai_choice=random.choice(include)
        global password
        if ai_choice == "uppercase":
            password = password + random.choice(string.ascii_uppercase)
        elif ai_choice == "lowercase":
            password = password + (random.choice(string.ascii_lowercase))
        elif ai_choice == "numbers":
            password = password + (random.choice("0123456789"))
        elif ai_choice == "symbols":
            password = password + (random.choice("~!@#$\/%^&*'\""))
        else :
            password = password + (random.choice(" "))
    print("\n"*2 +password+"\n"*2)
    password=""

while True:

    x=int(input("*"*20+"1.setting 2.The password generator"))

    if(x==1):
        Setting()
    elif(x==2):
        Password_generator()
    else:
        x=input("*"*20+"1.setting 2.The password generator")