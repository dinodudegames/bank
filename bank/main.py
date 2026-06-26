import os
import time
import random

#RANDOM WORK LINES
work_lines = [
    "you worked as a cashier and earned +",
    "you worked at a gas station and earned +",
    "you did chores and earned +",
    "you coded and earned +",
    "you... you just got moeny for existing... +",
    "you mowned the neighbors lawn and earned +",
    "you dilivered mails and earned +",
    "you worked at construction site and earned +",
    "your uncle gave you +",
    "here you go +",
    "mhm +",
    "ok +",
    "you gave dropshipping a try +",
    "dilivered a package +"
]

ht = ["head", "tails"]

symbols = ["🍒", "🍋", "⭐", "💎", "7️⃣"]

#save
def save():
    with open(path, "w") as user:
        user.write(f"{password}\n")
        user.write(f"{balance}\n")
        user.write(f"{wallet}\n")
        user.write(f"{date}\n")
        user.write(f"{daily_date}\n")
        
        user.write(f"{better_tools}\n")
        user.write(f"{work_gloves}\n")
        user.write(f"{bicycle}\n")
        user.write(f"{used_car}\n")
        user.write(f"{working_van}\n")
        
        user.write(f"{coffee}\n")
        user.write(f"{energy_drink}\n")
        user.write(f"{productivity_course}\n")
        
        user.write(f"{gaming_chair}\n")
        user.write(f"{mansion}\n")
        user.write(f"{private_jet}\n")
        user.write(f"{moon_base}\n")

        user.write(f"{printer}\n")


print("1 - login into existing account")
print("2 - create new account")
print("3 - remove account")
print("4 - change password")

login = False
username = None
path = None
log_path = None
last_time = 0


try:
    choice = int(input("> "))
except ValueError:
    print("invalid character")
    exit()

if choice not in [1, 2, 3, 4]:
    print("cannot proceed")
    exit()

# ---------------- LOGIN ----------------
if choice == 1:
    username = input("username : ")
    login_password = input("password : ")

    path = f"bank/{username}.txt"
    log_path = f"bank/{username}_log.txt"

    if os.path.exists(path):
        with open(path, "r") as user:
            lines = user.readlines()

        user_password = lines[0].strip()

        if user_password == login_password:
            print("login was successful")
            login = True

            # make sure log file exists
            open(log_path, "a").close()

        else:
            print("password is incorrect")
    else:
        print("account doesn't exist")

# ---------------- CREATE ACCOUNT ----------------
elif choice == 2:
    username = input("username : ")
    password = input("password : ")

    path = f"bank/{username}.txt"
    log_path = f"bank/{username}_log.txt"
    local_time_temporary_use = time.strftime("%Y-%m-%d")


    if not os.path.exists(path):
        with open(path, "w") as user:
            user.write(password + "\n")                        # pass
            user.write("0\n")                                  # balance
            user.write("0\n")                                  # wallet
            user.write(str(local_time_temporary_use) + "\n")  # date
            user.write("2000-01-01\n")                        # daily_date
            
            user.write("0\n")                                  # better tools
            user.write("0\n")                                  # work gloves
            user.write("0\n")                                  #bicycle
            user.write("0\n")                                   #used car
            user.write("0\n")                                   #working van
            
            user.write("0\n")                                   #coffee
            user.write("0\n")                                   #energy_drink
            user.write("0\n")                                   #productivity_course
            
            user.write("0\n")                                   #gaming chair   50 000
            user.write("0\n")                                   #mansion   1 000 000
            user.write("0\n")                                   #priv jet   50 000 000
            user.write("0\n")                                   #moon base   1 000 000 000
            
            user.write("0\n")                                   #printer

        open(log_path, "w").close()

        print("account created successfully")
        login = True
    else:
        print("user already exists")

# --------------- REMOVE ACCOUNT ---------------        
elif choice == 3:
    del_acc = input("user : ")
    del_password = input("password :")

    path = f"bank/{del_acc}.txt"
    log_path = f"bank/{del_acc}_log.txt"

    if os.path.exists(path):

        with open(path) as user:
            lines = user.readlines()

        password = lines[0].strip()

        if del_password == password:

            os.remove(path)
            os.remove(log_path)

        else:
            print("incorrect password")

    else:
        print("no such user in library")

#----------------- CHANGE PASSWORD ------------------
elif choice == 4:
    pass_change_user = input("user : ")
    pass_change_password = input("password : ")

    path = f"bank/{pass_change_user}.txt"

    if os.path.exists(path):

        with open(path) as user:
            lines = user.readlines()

        password = lines[0].strip()

        if pass_change_password == password:

            new_password = input("new password :")

            print(f"Are you sure to change your passowrd to {new_password} ?")
            print(
                "1 - yes\n"
                "2 - no"
            )

            try:
                confirm = int(input("> "))
            except ValueError:
                print("invalid character")
                exit()

            if confirm not in [1,2]:
                print("cannot proceed")
            
            else:       
                
            #CHANGE PASSWORD

                if confirm == 1:

                    with open(path) as user:
                        lines = user.readlines()

                    password = lines[0]
                    balance = float(lines[1])
                    wallet = float(lines[2])
                    date = str(lines[3]).strip()
                    daily_date = lines[4].strip()   
                    
                    better_tools = int(lines[5])
                    work_gloves = int(lines[6])
                    bicycle = int(lines[7])
                    used_car = int(lines[8])
                    working_van = int(lines[9])

                    coffee = int(lines[10])
                    energy_drink = int(lines[11])
                    productivity_course = int(lines[12])

                    gaming_chair = int(lines[13])
                    mansion = int(lines[14])
                    private_jet = int(lines[15])
                    moon_base = int(lines[16])

                    printer = int(lines[17])

                    with open(path, "w") as user:
                        user.write(str(new_password) + "\n")
                        user.write(str(balance) + "\n")
                        user.write(str(wallet) + "\n")
                        user.write(date + "\n")
                        user.write(daily_date + "\n")   

                        user.write(str(better_tools) + "\n")
                        user.write(str(work_gloves) + "\n")
                        user.write(str(bicycle) + "\n")
                        user.write(str(used_car) + "\n")
                        user.write(str(working_van) + "\n")
                        
                        user.write(str(coffee) + "\n")
                        user.write(str(energy_drink) + "\n")
                        user.write(str(productivity_course) + "\n")

                        user.write(str(gaming_chair) + "\n")
                        user.write(str(mansion) + "\n")
                        user.write(str(private_jet) + "\n")
                        user.write(str(moon_base) + "\n")

                        user.write(str(printer) + "\n")
                        

                    print(f"password has successfully been changed to {new_password}")

                elif confirm == 2:
                    print("oki doki")        

# ---------------- BANK SYSTEM ----------------
if login:
    with open(path, "r") as user:
        lines = user.readlines()

    password = user_password
    balance = float(lines[1])
    wallet = float(lines[2])
    date = str(lines[3]).strip()
    daily_date = lines[4].strip()
      
    better_tools = int(lines[5])
    work_gloves = int(lines[6])
    bicycle = int(lines[7])
    used_car = int(lines[8])
    working_van = int(lines[9])
    
    coffee = int(lines[10])
    energy_drink = int(lines[11])
    productivity_course = int(lines[12])
    
    gaming_chair = int(lines[13])
    mansion = int(lines[14])
    private_jet = int(lines[15])
    moon_base = int(lines[16])

    printer = int(lines[17])
    

    #----------------- INTEREST -----------------
    today = time.strftime("%Y-%m-%d")

    if today != date:
        #3%
        balance = round(balance * 1.03, 2)
        date = today

        #save data
        save()


    while True:
        print("\n1 - view balance")
        print("2 - deposit money")
        print("3 - withdraw money")
        print("4 - claim daily reward")
        print("5 - work")
        print("6 - shop")
        print("7 - casino")
        print("0 - exit")

        try:
            choice = int(input("> "))
        except ValueError:
            print("invalid character")
            continue

        # VIEW BALANCE
        if choice == 1:
            print(f"balance = {balance}")
            print(f"wallet = {wallet}")

            print("\n--- UPGRADES ---")
            if better_tools == 1: print("🔧 better tools")
            if work_gloves == 1: print("🧤 work gloves")
            if bicycle == 1: print("🚲 bicycle")
            if used_car == 1: print("🚗 used car")
            if working_van == 1: print("🚐 working van")
            if coffee == 1: print("☕ coffee")
            if energy_drink == 1: print("⚡ energy drink")
            if productivity_course == 1: print("📚 productivity course")
            if printer == 1: print("🖨️ printer")

            print("\n--- FLEX ---")
            if gaming_chair == 0 and mansion == 0 and private_jet == 0 and moon_base == 0:
                print("you are a proud owner of absolutely nothing 💀")
            else:
                if gaming_chair > 0: print(f"🪑 gaming chairs: {gaming_chair}")
                if mansion > 0: print(f"🏠 mansions: {mansion}")
                if private_jet > 0: print(f"✈️ private jets: {private_jet}")
                if moon_base > 0: print(f"🌙 moon bases: {moon_base}")
                

            with open(log_path, "a") as log:
                log.write(f"viewed balance [{time.ctime(time.time())}]\n")

        # DEPOSIT
        elif choice == 2:
            try:
                amount = float(input("deposit amount: "))
            except ValueError:
                print("invalid input")
                continue

            if amount < 0:
                print("cannot deposit negative amount")

                with open(log_path, "a") as log:
                    log.write(f"failed deposit (negative)[{time.ctime(time.time())}]\n")

            elif wallet < amount:
                print("not enough money")

                with open(log_path, "a") as log:
                    log.write(f"failed deposit (not enough wallet) [{time.ctime(time.time())}]\n")

            else:
                wallet -= amount
                balance += amount

                save()

                with open(log_path, "a") as log:
                    log.write(f"deposit: {amount} [{time.ctime(time.time())}]\n")

        # WITHDRAW
        elif choice == 3:
            try:
                amount = float(input("withdraw amount: "))
            except ValueError:
                print("invalid input")
                continue

            if amount < 0:
                print("cannot withdraw negative amount")

                with open(log_path, "a") as log:
                    log.write(f"failed withdraw (negative) [{time.ctime(time.time())}]\n")

            elif balance < amount:
                print("not enough balance")

                with open(log_path, "a") as log:
                    log.write(f"failed withdraw (insufficient balance) [{time.ctime(time.time())}]\n")

            else:
                balance -= amount
                wallet += amount

                save()

                with open(log_path, "a") as log:
                    log.write(f"withdraw: {amount} [{time.ctime(time.time())}]\n")
        
        #DAILY REWARD
        elif choice == 4:
            if time.strftime("%Y-%m-%d") != daily_date: 

                balance += 100
                daily_date = str(time.strftime("%Y-%m-%d")) 

                save()

                with open(log_path, "a") as log:
                    log.write(f"Claimed daily reward [{time.ctime(time.time())}]\n")
                
            else:
                print("alredy claimed the reward for today")

                with open(log_path, "a") as log:
                    log.write(f"Could not claim daily reward [{time.ctime(time.time())}]\n")

        #WORK
        elif choice == 5:

            now = time.time()
            cooldown = 30
            
            if coffee == 1:
                cooldown -= 2
            
            if energy_drink == 1:
                cooldown -= 5

            if productivity_course == 1:
                cooldown -= 10
            
            if now - last_time > cooldown:

                    last_time = now

                    #randmom reward
                    reward = random.randint(20, 120)

                    if printer == 1:
                        reward = round(reward + 100)

                    if better_tools == 1:
                        reward = round(reward * 1.1, 2)
                    
                    if work_gloves == 1:
                        reward = round(reward * 1.15, 2)

                    if bicycle == 1:
                        reward = round(reward * 1.25, 2)

                    if used_car == 1:
                        reward = round(reward * 1.5, 2)

                    if working_van == 1:
                        reward = round(reward * 2, 2)

                    line = random.choice(work_lines)
                    print(line,reward)

                    wallet += reward

                    save()

                    with open(log_path, "a") as log:
                        log.write(f"work: earned {reward} [{time.ctime(time.time())}]\n")
                
            else:
                print(f"cannot work for another {int( cooldown - (now - last_time))} seconds")

                with open(log_path, "a") as log:
                    log.write(f"work: cooldown [{time.ctime(time.time())}]\n")

            
        #-------------------------- SHOP -----------------------------
        elif choice == 6:

            #menu
            print("what would you like to buy")
            print("------------- INCOME -------------")
            print("1 - better tools")
            print("2 - work gloves")
            print("3 - bisycle")
            print("4 - used_car")
            print("5 - working van")
            print("------------ COOLDOWN ------------")
            print("6 - coffee")
            print("7 - energy drink")
            print("8 - productivity course")
            print("-------------- FLEX --------------")
            print("9 - gaming chair")
            print("10 - mansion")
            print("11 - private jet")
            print("12 - moon base")


            #choice 

            try:
                purchase = int(input(">"))
            except ValueError:
                print("invalid character")
                continue

            #shop

            if purchase == 1:
                print(
                    "BETTER TOOLS\n"
                    "\n"
                    "COST : 500\n"
                    "\n"
                    "EFFECTS\n"
                    "10% more income\n"
                )

                print(
                    "would you like to purchase?\n"
                    "1 -yes\n"
                    "2 -no"
                )


                #confirm
                try:
                    confirm = int(input("> "))
                except ValueError:
                    print("invalid character")
                    continue

                if confirm == 1:
                    
                    if better_tools == 0:
                        print(f"wallet : {wallet}")
                        print(f"balance : {balance}")
                        print(
                            "how would you like to pay"
                            "\n"
                            "1 -cash (wallet)\n"
                            "2 - card (balance)\n"
                        )

                        #cach/card

                        try:
                            cash_card = int(input("> "))
                        except ValueError:
                            print("invalid_character")
                            continue

                        if cash_card == 1:

                            if wallet >= 500:

                                better_tools += 1
                                wallet -= 500

                                print("purchase was successful (+1 better_tools [max] )")

                                save()

                                with open(log_path, "a") as log:
                                    log.write(f"shop: bought better_tools (cash) [{time.ctime(time.time())}]\n")

                            else:
                                print("not enough cash")

                            
                        elif  cash_card == 2:

                            if balance >= 500:

                                better_tools += 1
                                balance -= 500

                                print("purchase was succesful (+1 better_tools [max] )")

                                save()

                                with open(log_path, "a") as log:
                                    log.write(f"shop: bought better_tools (card) [{time.ctime(time.time())}]\n")
                            
                            else:
                                print("card declined")

                        else:
                            print("cannot proceed")


                    else:
                        print("you already have max amount of 'better_tools' ")

                elif confirm == 2:
                    print("oki doki")
                
                else:
                    print("cannot proceed")

            #next purchase (2)

            elif purchase == 2:
                print(
                    "WORK GLOVES\n"
                    "\n"
                    "COST : 1,500\n"
                    "\n"
                    "EFFECTS\n"
                    "\n"
                    "15% more income"
                )

                print(
                    "would you like to purchase?\n"
                    "1 -yes\n"
                    "2 -no"
                )

                #confirm
                try:
                    confirm = int(input("> "))
                except ValueError:
                    print("invalid character")
                    continue

                if confirm == 1:
                    
                    if work_gloves == 0:
                        print(f"wallet : {wallet}")
                        print(f"balance : {balance}")
                        print(
                            "how would you like to pay"
                            "\n"
                            "1 -cash (wallet)\n"
                            "2 - card (balance)\n"
                        )

                        #cach/card

                        try:
                            cash_card = int(input("> "))
                        except ValueError:
                            print("invalid_character")
                            continue

                        if cash_card == 1:

                            if wallet >= 1500:

                                work_gloves += 1
                                wallet -= 1500

                                print("purchase was successful (+1 work_gloves [max] )")

                                save()

                                with open(log_path, "a") as log:
                                    log.write(f"shop: bought work_gloves (cash) [{time.ctime(time.time())}]\n")

                            else:
                                print("not enough cash")

                            
                        elif  cash_card == 2:

                            if balance >= 1500:

                                work_gloves += 1
                                balance -= 1500

                                print("purchase was succesful (+1 work_gloves [max] )")

                                save()

                                with open(log_path, "a") as log:
                                    log.write(f"shop: bought work_gloves (card) [{time.ctime(time.time())}]\n")
                            
                            else:
                                print("card declined")

                        else:
                            print("cannot proceed")


                    else:
                        print("you already have max amount of 'work_gloves' ")

                elif confirm == 2:
                    print("oki doki")
                
                else:
                    print("cannot proceed")

            #purchace 3

            elif purchase == 3:
                print(
                    "BICYCLE\n"
                    "\n"
                    "COST : 5,000\n"
                    "\n"
                    "EFFECTS\n"
                    "25% more income\n"
                )

                print(
                    "would you like to purchase?\n"
                    "1 -yes\n"
                    "2 -no"
                )


                #confirm
                try:
                    confirm = int(input("> "))
                except ValueError:
                    print("invalid character")
                    continue

                if confirm == 1:
                    
                    if bicycle == 0:
                        print(f"wallet : {wallet}")
                        print(f"balance : {balance}")
                        print(
                            "how would you like to pay"
                            "\n"
                            "1 -cash (wallet)\n"
                            "2 - card (balance)\n"
                        )

                        #cach/card

                        try:
                            cash_card = int(input("> "))
                        except ValueError:
                            print("invalid_character")
                            continue

                        if cash_card == 1:

                            if wallet >= 5000:

                                bicycle += 1
                                wallet -= 5000

                                print("purchase was successful (+1 bicycle [max] )")

                                save()

                                with open(log_path, "a") as log:
                                    log.write(f"shop: bought bicycle (cash) [{time.ctime(time.time())}]\n")

                            else:
                                print("not enough cash")

                            
                        elif  cash_card == 2:

                            if balance >= 5000:

                                bicycle += 1
                                balance -= 5000

                                print("purchase was succesful (+1 bicycle [max] )")

                                save()

                                with open(log_path, "a") as log:
                                    log.write(f"shop: bought bicycle (card) [{time.ctime(time.time())}]\n")
                            
                            else:
                                print("card declined")

                        else:
                            print("cannot proceed")


                    else:
                        print("you already have max amount of 'bicycle' ")

                elif confirm == 2:
                    print("oki doki")
                
                else:
                    print("cannot proceed")

            #purchace 4
            elif purchase == 4:
                print(
                    "USED CAR\n"
                    "\n"
                    "COST : 20,000\n"
                    "\n"
                    "EFFECTS\n"
                    "50% more income\n"
                )

                print(
                    "would you like to purchase?\n"
                    "1 -yes\n"
                    "2 -no"
                )


                #confirm
                try:
                    confirm = int(input("> "))
                except ValueError:
                    print("invalid character")
                    continue

                if confirm == 1:
                    
                    if used_car == 0:
                        print(f"wallet : {wallet}")
                        print(f"balance : {balance}")
                        print(
                            "how would you like to pay"
                            "\n"
                            "1 -cash (wallet)\n"
                            "2 - card (balance)\n"
                        )

                        #cach/card

                        try:
                            cash_card = int(input("> "))
                        except ValueError:
                            print("invalid_character")
                            continue

                        if cash_card == 1:

                            if wallet >= 20000:

                                used_car += 1
                                wallet -= 20000

                                print("purchase was successful (+1 used_car [max] )")

                                save()

                                with open(log_path, "a") as log:
                                    log.write(f"shop: bought used_car (cash) [{time.ctime(time.time())}]\n")

                            else:
                                print("not enough cash")

                            
                        elif  cash_card == 2:

                            if balance >= 20000:

                                used_car += 1
                                balance -= 20000

                                print("purchase was succesful (+1 used_car [max] )")

                                save()

                                with open(log_path, "a") as log:
                                    log.write(f"shop: bought used_car (card) [{time.ctime(time.time())}]\n")
                            
                            else:
                                print("card declined")

                        else:
                            print("cannot proceed")


                    else:
                        print("you already have max amount of 'used_car' ")

                elif confirm == 2:
                    print("oki doki")
                
                else:
                    print("cannot proceed")            

            #purchase 5
            elif purchase == 5:
                print(
                    "WORKING VAN\n"
                    "\n"
                    "COST : 100,000\n"
                    "\n"
                    "EFFECTS\n"
                    "100% more income\n"
                )

                print(
                    "would you like to purchase?\n"
                    "1 -yes\n"
                    "2 -no"
                )


                #confirm
                try:
                    confirm = int(input("> "))
                except ValueError:
                    print("invalid character")
                    continue

                if confirm == 1:
                    
                    if working_van == 0:
                        print(f"wallet : {wallet}")
                        print(f"balance : {balance}")
                        print(
                            "how would you like to pay"
                            "\n"
                            "1 -cash (wallet)\n"
                            "2 - card (balance)\n"
                        )

                        #cach/card

                        try:
                            cash_card = int(input("> "))
                        except ValueError:
                            print("invalid_character")
                            continue

                        if cash_card == 1:

                            if wallet >= 100000:

                                working_van += 1
                                wallet -= 100000

                                print("purchase was successful (+1 working_van [max] )")

                                save()

                                with open(log_path, "a") as log:
                                    log.write(f"shop: bought working_van (cash) [{time.ctime(time.time())}]\n")

                            else:
                                print("not enough cash")

                            
                        elif  cash_card == 2:

                            if balance >= 100000:

                                working_van += 1
                                balance -= 100000

                                print("purchase was succesful (+1 working_van [max] )")

                                save()

                                with open(log_path, "a") as log:
                                    log.write(f"shop: bought working_van (card) [{time.ctime(time.time())}]\n")
                            
                            else:
                                print("card declined")

                        else:
                            print("cannot proceed")


                    else:
                        print("you already have max amount of 'working_van' ")

                elif confirm == 2:
                    print("oki doki")
                
                else:
                    print("cannot proceed")

            #purchase 6

            elif purchase == 6:
                print(
                    "COFFEE\n"
                    "\n"
                    "COST : 1,000\n"
                    "\n"
                    "EFFECTS\n"
                    "\n"
                    "-2 seconds from work cooldown"
                )

                print(
                    "would you like to purchase?\n"
                    "1 -yes\n"
                    "2 -no"
                )

                #confirm
                try:
                    confirm = int(input("> "))
                except ValueError:
                    print("invalid character")
                    continue

                if confirm == 1:
                    
                    if coffee == 0:
                        print(f"wallet : {wallet}")
                        print(f"balance : {balance}")
                        print(
                            "how would you like to pay"
                            "\n"
                            "1 -cash (wallet)\n"
                            "2 - card (balance)\n"
                        )

                        #cach/card

                        try:
                            cash_card = int(input("> "))
                        except ValueError:
                            print("invalid_character")
                            continue

                        if cash_card == 1:

                            if wallet >= 1000:

                                coffee += 1
                                wallet -= 1000

                                print("purchase was successful (+1 coffee [max] )")

                                save()

                                with open(log_path, "a") as log:
                                    log.write(f"shop: bought coffee (cash) [{time.ctime(time.time())}]\n")

                            else:
                                print("not enough cash")

                            
                        elif  cash_card == 2:

                            if balance >= 1000:

                                coffee += 1
                                balance -= 1000

                                print("purchase was succesful (+1 coffee [max] )")

                                save()

                                with open(log_path, "a") as log:
                                    log.write(f"shop: bought coffee (card) [{time.ctime(time.time())}]\n")
                            
                            else:
                                print("card declined")

                        else:
                            print("cannot proceed")


                    else:
                        print("you already have max amount of 'coffee' ")

                elif confirm == 2:
                    print("oki doki")
                
                else:
                    print("cannot proceed")

            #purchase 7

            elif purchase == 7:
                print(
                    "ENERGY DRINK\n"
                    "\n"
                    "COST : 5,000\n"
                    "\n"
                    "EFFECTS\n"
                    "\n"
                    "-5 seconds from work cooldown"
                )

                print(
                    "would you like to purchase?\n"
                    "1 -yes\n"
                    "2 -no"
                )

                #confirm
                try:
                    confirm = int(input("> "))
                except ValueError:
                    print("invalid character")
                    continue

                if confirm == 1:
                    
                    if energy_drink == 0:
                        print(f"wallet : {wallet}")
                        print(f"balance : {balance}")
                        print(
                            "how would you like to pay"
                            "\n"
                            "1 -cash (wallet)\n"
                            "2 - card (balance)\n"
                        )

                        #cach/card

                        try:
                            cash_card = int(input("> "))
                        except ValueError:
                            print("invalid_character")
                            continue

                        if cash_card == 1:

                            if wallet >= 5000:

                                energy_drink += 1
                                wallet -= 5000

                                print("purchase was successful (+1 enery_drink [max] )")

                                save()

                                with open(log_path, "a") as log:
                                    log.write(f"shop: bought energy_drink (cash) [{time.ctime(time.time())}]\n")

                            else:
                                print("not enough cash")

                            
                        elif  cash_card == 2:

                            if balance >= 5000:

                                energy_drink += 1
                                balance -= 5000

                                print("purchase was succesful (+1 energy_drink [max] )")

                                save()

                                with open(log_path, "a") as log:
                                    log.write(f"shop: bought energy_drink (card) [{time.ctime(time.time())}]\n")
                            
                            else:
                                print("card declined")

                        else:
                            print("cannot proceed")


                    else:
                        print("you already have max amount of 'work_gloves' ")

                elif confirm == 2:
                    print("oki doki")
                
                else:
                    print("cannot proceed")

            #purchase 8

            elif purchase == 8:
                print(
                    "PRODUCTIVITY COURSE\n"
                    "\n"
                    "COST : 25,000\n"
                    "\n"
                    "EFFECTS\n"
                    "\n"
                    "-10 seconds from work cooldown"
                )

                print(
                    "would you like to purchase?\n"
                    "1 -yes\n"
                    "2 -no"
                )

                #confirm
                try:
                    confirm = int(input("> "))
                except ValueError:
                    print("invalid character")
                    continue

                if confirm == 1:
                    
                    if productivity_course == 0:
                        print(f"wallet : {wallet}")
                        print(f"balance : {balance}")
                        print(
                            "how would you like to pay"
                            "\n"
                            "1 -cash (wallet)\n"
                            "2 - card (balance)\n"
                        )

                        #cach/card

                        try:
                            cash_card = int(input("> "))
                        except ValueError:
                            print("invalid_character")
                            continue

                        if cash_card == 1:

                            if wallet >= 25000:

                                productivity_course += 1
                                wallet -= 25000

                                print("purchase was successful (+1 productivity_course [max] )")

                                save()

                                with open(log_path, "a") as log:
                                    log.write(f"shop: bought productivity_course (cash) [{time.ctime(time.time())}]\n")

                            else:
                                print("not enough cash")

                            
                        elif  cash_card == 2:

                            if balance >= 25000:

                                productivity_course += 1
                                balance -= 25000

                                print("purchase was succesful (+1 productivity_course [max] )")

                                save()

                                with open(log_path, "a") as log:
                                    log.write(f"shop: bought productivity_course (card) [{time.ctime(time.time())}]\n")
                            
                            else:
                                print("card declined")

                        else:
                            print("cannot proceed")


                    else:
                        print("you already have max amount of 'productivity_course' ")

                elif confirm == 2:
                    print("oki doki")
                
                else:
                    print("cannot proceed")
            
            #purchase 9

            elif purchase == 9:
                print(
                    "GAMING CHAIR\n"
                    "\n"
                    "COST : 50,000\n"
                    "\n"
                    "EFFECTS\n"
                    "\n"
                    "absolutly nothing. you just have it"
                )

                print(
                    "would you like to purchase?\n"
                    "1 -yes\n"
                    "2 -no"
                )

                #confirm
                try:
                    confirm = int(input("> "))
                except ValueError:
                    print("invalid character")
                    continue

                if confirm == 1:
                    
                        print(f"wallet : {wallet}")
                        print(f"balance : {balance}")
                        print(
                            "how would you like to pay"
                            "\n"
                            "1 -cash (wallet)\n"
                            "2 - card (balance)\n"
                        )

                        #cach/card

                        try:
                            cash_card = int(input("> "))
                        except ValueError:
                            print("invalid_character")
                            continue

                        if cash_card == 1:

                            if wallet >= 50000:

                                gaming_chair += 1
                                wallet -= 50000

                                print("purchase was successful (+1 gaming_chair)")

                                save()

                                with open(log_path, "a") as log:
                                    log.write(f"shop: bought gaming_chair (cash) [{time.ctime(time.time())}]\n")

                            else:
                                print("not enough cash")

                            
                        elif  cash_card == 2:

                            if balance >= 50000:

                                gaming_chair += 1
                                balance -= 50000

                                print("purchase was succesful (+1 gaming_chair)")

                                save()

                                with open(log_path, "a") as log:
                                    log.write(f"shop: bought gaming_chair (card) [{time.ctime(time.time())}]\n")
                            
                            else:
                                print("card declined")

                        else:
                            print("cannot proceed")


                elif confirm == 2:
                    print("oki doki")
                
                else:
                    print("cannot proceed")


            #purchase 10

            elif purchase == 10:
                print(
                    "MANSION\n"
                    "\n"
                    "COST : 1,000,000\n"
                    "\n"
                    "EFFECTS\n"
                    "\n"
                    "absolutly nothing. you just have it"
                )

                print(
                    "would you like to purchase?\n"
                    "1 -yes\n"
                    "2 -no"
                )

                #confirm
                try:
                    confirm = int(input("> "))
                except ValueError:
                    print("invalid character")
                    continue

                if confirm == 1:
                    
                        print(f"wallet : {wallet}")
                        print(f"balance : {balance}")
                        print(
                            "how would you like to pay"
                            "\n"
                            "1 -cash (wallet)\n"
                            "2 - card (balance)\n"
                        )

                        #cach/card

                        try:
                            cash_card = int(input("> "))
                        except ValueError:
                            print("invalid_character")
                            continue

                        if cash_card == 1:

                            if wallet >= 1000000:

                                mansion += 1
                                wallet -= 1000000

                                print("purchase was successful (+1 mansion)")

                                save()

                                with open(log_path, "a") as log:
                                    log.write(f"shop: bought mansion (cash) [{time.ctime(time.time())}]\n")

                            else:
                                print("not enough cash")

                            
                        elif  cash_card == 2:

                            if balance >= 1000000:

                                mansion += 1
                                balance -= 1000000

                                print("purchase was succesful (+1 mansion)")

                                save()

                                with open(log_path, "a") as log:
                                    log.write(f"shop: bought mansion (card) [{time.ctime(time.time())}]\n")
                            
                            else:
                                print("card declined")

                        else:
                            print("cannot proceed")


                elif confirm == 2:
                    print("oki doki")
                
                else:
                    print("cannot proceed")


            #purchase 11

            elif purchase == 11:
                print(
                    "PRIVATE JET\n"
                    "\n"
                    "COST : 50,000,000\n"
                    "\n"
                    "EFFECTS\n"
                    "\n"
                    "absolutly nothing. you just have it"
                )

                print(
                    "would you like to purchase?\n"
                    "1 -yes\n"
                    "2 -no"
                )

                #confirm
                try:
                    confirm = int(input("> "))
                except ValueError:
                    print("invalid character")
                    continue

                if confirm == 1:
                    
                        print(f"wallet : {wallet}")
                        print(f"balance : {balance}")
                        print(
                            "how would you like to pay"
                            "\n"
                            "1 -cash (wallet)\n"
                            "2 - card (balance)\n"
                        )

                        #cach/card

                        try:
                            cash_card = int(input("> "))
                        except ValueError:
                            print("invalid_character")
                            continue

                        if cash_card == 1:

                            if wallet >= 50000000:

                                private_jet += 1
                                wallet -= 50000000

                                print("purchase was successful (+1 private_jet)")

                                save()

                                with open(log_path, "a") as log:
                                    log.write(f"shop: bought private_jet (cash) [{time.ctime(time.time())}]\n")

                            else:
                                print("not enough cash")

                            
                        elif  cash_card == 2:

                            if balance >= 50000000:

                                private_jet += 1
                                balance -= 50000000

                                print("purchase was succesful (+1 private_jet)")

                                save()

                                with open(log_path, "a") as log:
                                    log.write(f"shop: bought private_jet (card) [{time.ctime(time.time())}]\n")
                            
                            else:
                                print("card declined")

                        else:
                            print("cannot proceed")


                elif confirm == 2:
                    print("oki doki")
                
                else:
                    print("cannot proceed")

                
            #purchase 12

            elif purchase == 12:
                print(
                    "MOON BASE\n"
                    "\n"
                    "COST : 1,000,000,000\n"
                    "\n"
                    "EFFECTS\n"
                    "\n"
                    "absolutly nothing. you just have it"
                )

                print(
                    "would you like to purchase?\n"
                    "1 -yes\n"
                    "2 -no"
                )

                #confirm
                try:
                    confirm = int(input("> "))
                except ValueError:
                    print("invalid character")
                    continue

                if confirm == 1:
                    
                        print(f"wallet : {wallet}")
                        print(f"balance : {balance}")
                        print(
                            "how would you like to pay"
                            "\n"
                            "1 -cash (wallet)\n"
                            "2 - card (balance)\n"
                        )

                        #cach/card

                        try:
                            cash_card = int(input("> "))
                        except ValueError:
                            print("invalid_character")
                            continue

                        if cash_card == 1:

                            if wallet >= 1000000000:

                                moon_base += 1
                                wallet -= 1000000000

                                print("purchase was successful (+1 moon_base)")

                                save()

                                with open(log_path, "a") as log:
                                    log.write(f"shop: bought moon_base (cash) [{time.ctime(time.time())}]\n")

                            else:
                                print("not enough cash")

                            
                        elif  cash_card == 2:

                            if balance >= 1000000000:

                                moon_base += 1
                                balance -= 1000000000

                                print("purchase was succesful (+1 moon_base)")

                                save()

                                with open(log_path, "a") as log:
                                    log.write(f"shop: bought moon_base (card) [{time.ctime(time.time())}]\n")
                            
                            else:
                                print("card declined")

                        else:
                            print("cannot proceed")


                elif confirm == 2:
                    print("oki doki")
                
                else:
                    print("cannot proceed")

#------------------------ CASINO --------------------------

        elif choice == 7:
            
            print(
                "1 - coin flip\n"
                "2 - slots\n"
                "0 - back\n"
                "!!! CAN ONLY BET FROM WALLET !!!"
            )

            try:
                gamble = int(input("> "))
            except ValueError:
                print("invalid character")
                continue

            #coin flip

            if gamble == 1:
                
                print(
                    "1 - head\n"
                    "2 - tails\n"
                    "0 - back"
                )
                
                try:
                    head_tails = int(input("> "))
                except ValueError:
                    print("invalid character")
                    continue
                
                coin = random.choice(ht)

                if head_tails == 1:
                    
                    try:
                        bet = int(input("how much u wanna bet : "))
                    except ValueError:
                        print("invlaid character")
                        continue

                    if wallet >= bet:

                        if coin == "head":
                            
                            print("you won")
                            
                            wallet += bet*2

                            save()

                            with open(log_path, "a") as log:
                                log.write(f"casino: coin flip WIN +{bet*2} (heads) [{time.ctime(time.time())}]\n")

                            if random.randint(1, 100) == 1:
                                printer = 1
                                print("🖨️ you found a PRINTER!!!")
                                save()

                                with open(log_path, "a") as log:
                                    log.write(f"casino: PRINTER FOUND [{time.ctime(time.time())}]\n")

                        else:
                            
                            print("you have lost.")

                            wallet -= bet

                            save()

                            with open(log_path, "a") as log:
                                log.write(f"casino: coin flip LOSS -{bet} (heads) [{time.ctime(time.time())}]\n")
                    
                    else:
                        print("not enough cash")
                        continue

                elif head_tails == 2:

                    try:
                        bet = int(input("how much u wanna bet : "))
                    except ValueError:
                        print("invalid character")
                        continue

                    if wallet >= bet:

                        if coin == "tails":
                            
                            print("you won")
                            
                            wallet += bet*2

                            save()

                            with open(log_path, "a") as log:
                                log.write(f"casino: coin flip WIN +{bet*2} (tails) [{time.ctime(time.time())}]\n")

                            if random.randint(1, 100) == 1:
                                printer = 1
                                print("🖨️ you found a PRINTER!!!")
                                save()

                                with open(log_path, "a") as log:
                                    log.write(f"casino: PRINTER FOUND [{time.ctime(time.time())}]\n")

                        else:
                            
                            print("you have lost.")

                            wallet -= bet

                            save()

                            with open(log_path, "a") as log:
                                log.write(f"casino: coin flip LOSS -{bet} (tails) [{time.ctime(time.time())}]\n")
                    
                    else:
                        print("not enough cash")
                        continue

                elif head_tails == 0:
                    continue

                else:
                    print("cannot proceed")
                    continue
            
            elif gamble == 2:
                try:
                    bet = int(input("how much would you like to bet : "))
                except ValueError:
                    print("invcalid character")
                    continue

                if wallet >= bet:

                    s1 = random.choice(symbols)
                    s2 = random.choice(symbols)
                    s3 = random.choice(symbols)

                    print(f"[ {s1} | {s2} | {s3} ]")

                    
                    if s1 == s2 == s3 :
                        print("JACKPOT!!!!")
                        print(f"won {bet*10}")
                        wallet += bet*10
                        save()

                        with open(log_path, "a") as log:
                            log.write(f"casino: slots JACKPOT +{bet*10} [{time.ctime(time.time())}]\n")
                    
                    elif s1 == s2 or s2 == s3:
                        print(f"won {bet*2}")
                        wallet += bet*2
                        save()

                        with open(log_path, "a") as log:
                            log.write(f"casino: slots WIN +{bet*2} [{time.ctime(time.time())}]\n")

                    else:
                        print(f"lost {bet}")
                        wallet -= bet
                        save()

                        with open(log_path, "a") as log:
                            log.write(f"casino: slots LOSS -{bet} [{time.ctime(time.time())}]\n")
                
                else:
                    print("not enough cash")
                    continue




        # EXIT
        elif choice == 0:
            print("goodbye")
            with open(log_path, "a") as log:
                log.write(f"log out at [{time.ctime(time.time())}]")
            break

else:
    print("login failed or account not created")