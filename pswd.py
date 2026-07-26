def check_password():
    password=input("enter a password: ")
    length_ok=len(password)>=8
    has_number=any(char.isdigit() for char in password)
    has_upper=any(char.isupper() for  char in password)

    if length_ok and has_number and has_upper:
        print("Strong pasword!")
    elif length_ok and (has_number or has_upper):
        print("medium strength password.")
    else:
        print("week password")
check_password()
