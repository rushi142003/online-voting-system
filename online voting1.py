# Online Voting System

users = {
    "prashant": {"password": "123", "voted": False},
    "rahul": {"password": "111", "voted": False},
    "amit": {"password": "222", "voted": False}
}

votes = {
    "Python": 0,
    "Java": 0,
    "C++": 0
}

while True:
    print("\n===== ONLINE VOTING SYSTEM =====")
    print("1. Login & Vote")
    print("2. Show Result (Admin)")
    print("3. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        username = input("Username: ")
        password = input("Password: ")

        if username in users and users[username]["password"] == password:

            if users[username]["voted"]:
                print("You have already voted.")
            else:
                print("\nCandidates")
                print("1. Python")
                print("2. Java")
                print("3. C++")

                vote = input("Enter your vote: ")

                if vote == "1":
                    votes["Python"] += 1
                elif vote == "2":
                    votes["Java"] += 1
                elif vote == "3":
                    votes["C++"] += 1
                else:
                    print("Invalid Candidate")
                    continue

                users[username]["voted"] = True
                print("Vote Submitted Successfully!")

        else:
            print("Invalid Username or Password")

    elif choice == "2":
        admin = input("Enter Admin Password: ")

        if admin == "admin123":
            print("\n------ RESULT ------")
            for candidate, total in votes.items():
                print(candidate, ":", total)
        else:
            print("Wrong Admin Password")

    elif choice == "3":
        print("Thank You")
        break

    else:
        print("Invalid Choice")