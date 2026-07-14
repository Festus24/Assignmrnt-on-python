tasks = []

while True:
    print("To-DO LIST")
    print("1. View tasks")
    print("2. Add a task")
    print("3. Delete a task")
    print("4. Exit")
    
    choice = input("Enter your choice (1, 2, 3, or 4): ")
    
    if choice == '1':
        print("\nYour current tasks are:", tasks)
        
    elif choice == '2':
        new_task = input("\nEnter the task you want to add: ")
        tasks.append(new_task)
        print("Task added successfully!")
        
    
    elif choice == '3':
        print("Your current tasks are:", tasks)
        task_to_delete = input("Type the EXACT name of the task you want to delete: ")
        
        if task_to_delete in tasks:
            tasks.remove(task_to_delete)
            print("Task deleted!")
        else:
            print("Task not found. Make sure you typed it exactly as it appears.")
            
    
    elif choice == '4':
        print("Goodbye!")
        break
        
    else:
        print("Invalid choice. Please try again.")