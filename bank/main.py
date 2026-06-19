import os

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

    if not os.path.exists(path):
        with open(path, "w") as user:
            user.write(password + "\n")
            user.write("0\n")
            user.write("0\n")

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

    while True:
        print("\n1 - view balance")
        print("2 - deposit money")
        print("3 - withdraw money")
        print("4 - exit")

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
                log.write("viewed balance\n")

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
                    log.write("failed deposit (negative)\n")

            elif wallet < amount:
                print("not enough money")

                with open(log_path, "a") as log:
                    log.write("failed deposit (not enough wallet)\n")

            else:
                wallet -= amount
                balance += amount

                with open(path, "w") as user:
                    user.write(lines[0])
                    user.write(str(balance) + "\n")
                    user.write(str(wallet) + "\n")

                with open(log_path, "a") as log:
                    log.write(f"deposit: {amount}\n")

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
                    log.write("failed withdraw (negative)\n")

            elif balance < amount:
                print("not enough balance")

                with open(log_path, "a") as log:
                    log.write("failed withdraw (insufficient balance)\n")

            else:
                balance -= amount
                wallet += amount

                with open(path, "w") as user:
                    user.write(lines[0])
                    user.write(str(balance) + "\n")
                    user.write(str(wallet) + "\n")

                with open(log_path, "a") as log:
                    log.write(f"withdraw: {amount}\n")

        # EXIT
        elif choice == 4:
            print("goodbye")
            break

else:
    print("login failed or account not created")

