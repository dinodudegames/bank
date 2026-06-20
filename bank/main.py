import os
import time

print("1 - login into existing account")
print("2 - create new account")

login = False
username = None
path = None
log_path = None

try:
    choice = int(input("> "))
except ValueError:
    print("invalid character")
    exit()

if choice not in [1, 2]:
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
            user.write(password + "\n")
            user.write("0\n")
            user.write("0\n")
            user.write(str(local_time_temporary_use) + "\n")

        open(log_path, "w").close()

        print("account created successfully")
        login = True
    else:
        print("user already exists")

# ---------------- BANK SYSTEM ----------------
if login:
    with open(path, "r") as user:
        lines = user.readlines()

    balance = float(lines[1])
    wallet = float(lines[2])
    date = str(lines[3]).strip()

    while True:
        print("\n1 - view balance")
        print("2 - deposit money")
        print("3 - withdraw money")
        print("4 - claim daily reward")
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

                with open(path, "w") as user:
                    user.write(lines[0])
                    user.write(str(balance) + "\n")
                    user.write(str(wallet) + "\n")
                    user.write(date + "\n")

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

                with open(path, "w") as user:
                    user.write(lines[0])
                    user.write(str(balance) + "\n")
                    user.write(str(wallet) + "\n")
                    user.write(date + "\n")

                with open(log_path, "a") as log:
                    log.write(f"withdraw: {amount} [{time.ctime(time.time())}]\n")
        
        #DAILY REWARD
        elif choice == 4:
            if time.strftime("%Y-%m-%d") != date:

                balance += 100
                date = str(time.strftime("%Y-%m-%d"))

                with open(path, "w") as user:
                    user.write(lines[0])
                    user.write(str(balance) + "\n")
                    user.write(str(wallet) + "\n")
                    user.write(date + "\n")

                with open(log_path, "a") as log:
                    log.write(f"Claimed daily reward [{time.ctime(time.time())}]\n")
                
            else:
                print("alredy claimed the reward for today")

                with open(log_path, "a") as log:
                    log.write(f"Could not claim daily reward [{time.ctime(time.time())}]\n")


        # EXIT
        elif choice == 0:
            print("goodbye")
            with open(log_path, "a") as log:
                log.write(f"log out at [{time.ctime(time.time())}]")
            break

else:
    print("login failed or account not created")

