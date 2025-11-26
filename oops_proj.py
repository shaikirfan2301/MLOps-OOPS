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
                            5. press any other ke to exit
                           
                           -->""")
        

        if user_input == "1":
            self.signup()
        elif user_input == "2":
            self.signin()
        elif user_input == "3":
            self.my_post()
        elif user_input == "4":
            self.message_friend()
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


    def my_post(self):
        if self.logged_in == True:
            txt = input("Write your post here: ")
            print(f"Your post: {txt} has been published successfully!'")
            
        else:
            print("Please signin first to write a post.")
        print("\n")
        self.menu()


    def message_friend(self):
        if self.logged_in == True:
            friend = input("Enter your friend's name: ")
            msg = input("Enter your message: ")
            print(f'Your message: {msg} has been sent to {friend} successfully!')
        else:
            print("Please signin first to message a friend.")
            self.menu()
            
obj = chatbook()

