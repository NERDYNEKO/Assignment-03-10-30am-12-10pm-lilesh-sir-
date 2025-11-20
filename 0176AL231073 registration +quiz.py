logged_user = ""
logged = False
students = {}    


def register():
    global students

    print("registration ")
    u = input("username: ")
    p = input("password: ")

    if u in students:
        print("already registered")
        return

    
    name = input("name: ")
    gender = input("gender: ")
    dob = input("dob dd/mm/yy: ")
    roll = input("roll no: ")
    enroll = input("enrollment no: ")
    college = input("college: ")
    branch = input("branch: ")
    subject = input("subject: ")
    phone = input("phone: ")

   
    students[u] = {
        "password": p,
        "name": name,
        "gender": gender,
        "DOB": dob,
        "rollnumber": roll,
        "enrollment_number": enroll,
        "college": college,
        "branch": branch,
        "subject": subject,
        "phone_number": phone
    }

    print("done registration")


def login():
    global logged_user, logged

    print("login")
    u = input("username: ")
    p = input("password: ")

    if u in students and students[u]["password"] == p:
        logged_user = u
        logged = True
        print("logged in!")
    else:
        print("wrong info, try again")


def show_profile():
    global logged_user, logged
    if not logged:
        print("please login first")
        return

    print("profile")
    data = students[logged_user]
    for k, v in data.items():
        print(k, ":", v)
    print()


def update_profile():
    global logged_user, logged
    if not logged:
        print("login first please")
        return

    print("update profile ")
    data = students[logged_user]

    print("fields:")
    keys = list(data.keys())

  
    for i, f in enumerate(keys, 1):
        print(i, f)

    ch = int(input("choose field no: "))
    field = keys[ch - 1]

    new_val = input("new value: ")
    data[field] = new_val

    print("updated!\n")


def logout():
    global logged_user, logged

    if logged:
        logged = False
        logged_user = ""
        print("logged out")
    else:
        print("not logged in")


def terminate():
    print("bye")
    exit()


SCORE_FILE = "scores.txt"
quiz_questions = {
    "DSA": [
        ("What is time complexity of binary search?" ["O(n)", "O(log n)", "O(n^2)", "O(1)"], 2),
        ("Which data structure uses FIFO?" ["Stack", "Tree", "Queue", "Graph"], 3),
        ("Which is not stable sort?" ["Merge", "Bubble", "Heap", "Insertion"], 3),
        ("Linked list stores?"["contiguous", "nodes", "matrix", "string"], 2),
        ("Stack uses?" ["FIFO", "LIFO", "DFS", "Queue"], 2)
    ],
     "DBMS": [
        ("DBMS stands for?", ["DataBase Manage System", "Data Base Management System", "Data Bank Manage Server", "None"], 2),
        ("Key that uniquely identifies?", ["Foreign key", "Primary key", "Super key", "Candidate"], 2),
        ("SQL is?", ["Language", "DB", "Protocol", "Device"], 1),
        ("Which normal form removes partial dep?", ["1NF", "2NF", "3NF", "BCNF"], 2),
        ("DDL command?", ["insert", "update", "create", "delete"], 3)
    ],
    "PYTHON": [
        ("Which defines function?", ["func", "define", "def", "method"], 3),
        ("Mutable type?", ["string", "tuple", "list", "int"], 3),
        ("Keyword in python?", ["fun", "return", "integer", "string"], 2),
        ("Loop keyword?", ["go", "while", "start", "jump"], 2),
        ("Symbol for comments?", ["//", "#", "/* */", "??"], 2)
    ]
}
def quizlogin ()
global logged user
if not loged:
    print("log in first")
    return false
return true

def attempt_quiz():
     print("Categories: DSA / DBMS / PYTHON")
    cat = input("choose category: ").upper()
    
    print("starting quiz")
    questions = quiz_data[cat]
    random.shuffle(questions)
    
 score = 0
 user_ans = int(input("your ans: "))
        if user_ans == ans:
            score += 1
            

        print(f"Your Score: {score}/{total}")

def quiz_menu():
    while True:
        print("""
        QUIZ MENU 
        1. quiz login
        2. attempt quiz
        3. profile
        4. logout quiz
        5. back to main
        """)
ch = input("choice: ")

        if ch == '1':
            quiz_login()
        elif ch == '2':
            attempt_quiz()
        elif ch == '3':
            quiz_profile()
        elif ch == '4':
            logout()
        elif ch == '5':
            break
        else:
            print("error")

def main():
    print("Welcome in LNCT")
    response = input('''
        Choose option:
        1. Registration
        2. Login
        3. Profile
        4. Update profile
        5. Logout
        6. Main Menu
        7. Exit

            select option 1/2/3/4/5/6/7: ''')

    if response == '1':
        register()
    elif response == '2':
        login()
    elif response == '3':
        show_profile()
    elif response == '4':
        update_profile()
    elif response == '5':
        logout()
    elif response == '6':
        main()
    elif response == '7':
        terminate()
    else:
        print("Invalid Choice, Please select correct option")
        main()


main()
