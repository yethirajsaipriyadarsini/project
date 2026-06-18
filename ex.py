users = []

print(" WELCOME TO PYTHON BANK")

while True:
    print("\n1. Sign Up")
    print("2. Sign In")
    print("3. Exit")

    choice = int(input("Choose an option: "))

    match choice:

        case 1:
            user = {}

            print("\n SIGN UP")
            user["Name"] = input("Enter Name: ").strip()
            user["Username"] = input("Enter Username: ").strip().lower()
            user["Email"] = input("Enter Email: ").strip()
            user["Password"] = input("Enter Password: ").strip().lower()
            user["Balance"] = int(input("Enter Initial Balance: "))

            users.append(user)

            print("\nAccount Created Successfully!")
            print("Welcome to Python Bank,", user["Name"])

        case 2:
            print("\n SIGN IN")

            username = input("Enter Username: ").strip().lower()
            password = input("Enter Password: ").strip().lower()

            for user in users:

                if user["Username"] == username and user["Password"] == password:

                    print("\nLogin Successful!")
                    print("Welcome Back,", user["Name"])

                    while True:
                        print("\n BANK MENU ")
                        print("1. View Balance")
                        print("2. Deposit")
                        print("3. Withdraw")
                        print("4. Logout")

                        choice = int(input("Choose an option: "))

                        match choice:

                            case 1:
                                print("Current Balance:", user["Balance"])

                            case 2:
                                amount = int(input("Enter Deposit Amount: "))
                                user["Balance"] += amount
                                print("Amount Deposited Successfully")
                                print("New Balance:", user["Balance"])

                            case 3:
                                amount = int(input("Enter Withdrawal Amount: "))

                                if amount <= user["Balance"]:
                                    user["Balance"] -= amount
                                    print("Amount Withdrawn Successfully")
                                    print("New Balance:", user["Balance"])
                                else:
                                    print("Insufficient Balance!")

                            case 4:
                                print("Logged Out Successfully!")
                                break

                            case _:
                                print("Invalid Choice!")

                    break

            else:
                print("Invalid Username or Password!")

        case 3:
            print("Thank You For Using Python Bank")
            break

        case _:
            print("Invalid Choice!")