# Simple Todo App

todos = []

while True:
    print("\n=== Todo App ===")
    print("1. View Todos")
    print("2. Add Todo")
    print("3. Remove Todo")
    print("4. Exit")

    choice = input("Choose an option (1-4): ")

    if choice == "1":
        if not todos:
            print("No todos yet.")
        else:
            print("\nYour Todos:")
            for i, todo in enumerate(todos, start=1):
                print(f"{i}. {todo}")

    elif choice == "2":
        todo = input("Enter a new todo: ")
        todos.append(todo)
        print("Todo added!")

    elif choice == "3":
        if not todos:
            print("No todos to remove.")
        else:
            for i, todo in enumerate(todos, start=1):
                print(f"{i}. {todo}")

            try:
                index = int(input("Enter todo number to remove: ")) - 1
                removed = todos.pop(index)
                print(f"Removed: {removed}")
            except (ValueError, IndexError):
                print("Invalid selection.")

    elif choice == "4":
        print("Goodbye!")
        break

    else:
        print("Invalid choice. Try again.")