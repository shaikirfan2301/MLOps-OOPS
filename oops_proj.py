class chatbook:
    def __init__(self):
        self.username = ''
        self.password = ''
        self.logged_in = False
        self.menu()


    def menu(self):
        user_input = input("""Welcome to Chatbook! How would you like to proceed?
                            1. Press 1 to signup
                            2. Press 2 to signin
                            3. Press 3 to write a post
                            4. Press 4 to message a friend
                            5. press any other ke to exit""")
        

        if user_input == "1":
            self.signup()
        elif user_input == "2":
            self.signin()
        elif user_input == "3":
            pass
        elif user_input == "4":
            pass
        else:
            exit()

    
    def signup(self):
        email = input("Enter your email: ")
        password = input("Enter your password: ")
        self.username = email
        self.password = password 
        print("Signup successful!")
        print("\n")
        self.menu()

    def signin(self):
        if self.username == '' and self.password == '':
            print("Please signup first.")
        else:
            username = input("Enter your email/username here: ")
            password = input("Enter your password here: ")
            if username == self.username and password == self.password:
                print("Signin successful!")
                self.logged_in = True
            else:
                print("Invalid credentials. Please try again.")
            print("\n")
            self.menu()

            
obj = chatbook()

