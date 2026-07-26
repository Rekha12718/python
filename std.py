students={}
def add_students():
    name = input("enter student name: ")
    marks = int(input("enter Marks: "))
    students[name]=marks
    print(f"{name}added successfully!")

def view_students():
    if not students:
        print("no students yet!")
        return
    for name,marks in students.items():
        if marks >=90:
            grade="A"
        elif marks>=75:
            grade="B"
        elif marks>+50:
            grade="C"
        else:
            grade="fail"
        print(f"{name}:{marks}marks -> grade{grade}")

def main():
    while True:
        print("1. Add students")
        print("2. view all students")
        print("3. Exit")
        choice = input("choosa an option: ")

        if choice == "1":
            add_students()
        elif choice =="2":
            view_students()
        elif choice == "3":
            print("goodBye!")
            break
        else:
            print("invalid choice,Try again.")

main()