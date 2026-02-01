tasks = []

while True:
    print("To Do List Menu")
    print("1. Add task")
    print("2. View tasks")
    print("3. Remove task")
    print("4. Exit")

    try:
        choice = int(input("Choose an option: "))

        if choice == 1:
            task = input("Enter what to add on your list: ").lower()
            tasks.append(task)
            print("Task added")
        elif choice == 2:
            if not tasks:
                print("No tasks yet.")
            else:
                for i, task in enumerate(tasks):
                    print(f"{i+1}.{task}")
        elif choice == 3:
            remov = input("What would you like to remove: ").lower()
            if remov in tasks:
                tasks.remove(remov)
                print("Task removed.")
            else:
                print("Task not found. ")
        elif choice == 4:
            print("Goodbye!")
            break

        else:
            print("Invalid choice")
    except ValueError:
        print("Please enter a number")