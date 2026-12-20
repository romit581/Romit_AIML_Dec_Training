def username(u_name):
    if ' ' in u_name :
        print("Whitespace is not allowed")
        
    elif u_name.lower()=='admin' :
        print("Username cannot be named admin")
        
    elif len(u_name) < 5 :
        print("Username is weak")
        
    else:
        print(f"Welcome {u_name}")

u_name=input("Enter your username: ")
username(u_name)
