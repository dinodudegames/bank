import os

print("1 - login into existing accaunt")
print("2 - create new accaunt")
login = False

try:
    choice = int(input("> "))
except ValueError:
    print("invalid character")
    exit()

if not 1<=choice<=2:
    print("cannot proceeed")
    exit()

if choice == 1:
    username = input("username : ")
    login_password = input("password : ")

    path = f"bank/{username}.txt"

    if os.path.exists(path):
        user = open(path)
        lines = user.readlines()
        user_password = lines[0].strip()

        if user_password == login_password:
            print("login was sucessful")
            user.close()
            login = True

            log_path = f"bank/{username}_log.txt"
            log = open(log_path, 'w')
            log.close()


        else:
            print("password is incorrect")
            user.close()
            login = False
    
    else:
        print("account doesnt exists")


if choice == 2:

    new_username = input("username : ")
    new_password = input("password : ")

    path = f"bank/{new_username}.txt"

    if not os.path.exists(path):

        user = open(path, "w")
        user.write(new_password + "\n")
        user.write("0\n")
        user.write("0\n")
        user.close()

        username = new_username

        login = True

        path = f"bank/{username}.txt"

        log_path = f"bank/{username}_log.txt"
        log = open(log_path, 'w')
        log.close()

    else:
        print("user already exists")

if login == True:
    
    user = open(path)
    lines = user.readlines()
    balance = float(lines[1])
    wallet = float(lines[2])
    user.close()

    while True:
        
        print("1 - veiw balance")
        print("2 - deposit money")
        print("3 - withdraw money")

        try:
            choice = int(input("> "))
        except ValueError:
            print("invalid character")
            continue

        if choice == 1:
            print(f"balance = {balance}")
            print(f"wallet = {wallet}")

            log = open(log_path, "a")
            log.write("veiwed balance\n")
            log.close()


        elif choice == 2:
            print(f"wallet = {wallet}")

            try:
                deposit_bal = float(input("how much would you like to deposit: "))
            except ValueError:
                print("invalid characters")
                continue

            if deposit_bal < 0:
                print("cannot deposit negative balance")

                log = open(log_path, "a")
                log.write("could not deposit negative balance\n")
                log.close()

            else:

                if wallet < deposit_bal:
                    print("not enough money")

                    log = open(log_path, "a")
                    log.write("not enough banace\n")
                    log.close()

                else:
                    wallet -= deposit_bal
                    balance += deposit_bal
                    password = lines[0].strip()

                    user = open(path, "w")
                    user.write(password + "\n")
                    user.write(str(balance) + "\n")
                    user.write(str(wallet) + "\n")
                    user.close()

                    log = open(log_path, "a")
                    log.write(f"deposit : {deposit_bal}\n")
                    log.close()
            
        elif choice == 3:
            print(f"balance = {balance}")

            try:
                withdraw_amount = float(input("how much would u like to withdraw : "))
            except ValueError:
                print("invalid characters")
                continue

            if  withdraw_amount < 0:
                print("cannot withdraw negative amount")

                log = open(log_path, "a")
                log.write("can not withdraw negative amount\n")
                log.close()

            else:

                if balance < withdraw_amount:
                    print("not enough balance in bank!")

                    log = open(log_path, "a")
                    log.write("not enough balance in bank\n")
                    log.close()
                
                else:
                    
                    balance -= withdraw_amount
                    wallet += withdraw_amount
                    password = lines[0].strip()

                    user = open(path, "w")
                    user.write(password + "\n")
                    user.write(str(balance) + "\n")
                    user.write(str(wallet) + "\n")
                    user.close()

                    log = open(log_path, "a")
                    log.write(f"withdraw : {withdraw_amount}\n")
                    log.close()

else:
    print("reopen and create acc")        



