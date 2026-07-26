def todo_list():
    tasks=[]
    while True:
        print("\n1. Add task\n2. view tasks\n3. Remove task\n4. Exit")
        choice=input("choose an option: ")

        if choice=='1':
            task=input("enter a task: ")
            tasks.append(task)
            print("task Added!")
        elif choice=="2":
            if not tasks:
                print("no tasks are yet!")
            for i,t in enumerate(tasks,1):
                print(f"{i}.{t}")
        elif choice =="3":
            num = int(input("enter the task number to remove"))
            if 1<=num<=len(tasks):
                removed = tasks.pop(num-1)
                print(f"removed:{removed}")
            else:
                print("Invalid task number.")
        elif choice=="4":
            print("goodbye!")
            break
        else:
            print("invalid choice")
todo_list()


