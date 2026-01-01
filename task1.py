to_do_list =[]

def show_menu():
    print("\n====== TO-DO LIST APPLICATION ======")
    print("1. Add Task")
    print("2. View Task")
    print("3. Update Task")
    print("4. Mark Task as Completed")
    print("5. Delect Task")
    print("6. Exit")

while True:
    show_menu()
    choice = input("Enter your choice: ")

    if choice == '1':
        task = input("Enter task: ")
        to_do_list.append({"task": task, "status": "Pending"})
        print("Task added successfully ! ")

    elif choice == '2':
        if not to_do_list:
            print("No task available.")
        else:
            print("\nYour Tasks:")
            for i, t in enumerate(to_do_list, 1):
                print(f"{i}. {t['task']} - {t['status']}")        
                
    elif choice =='3':
        task_no = int(input("Enter task number to update:"))
        if 0 < task_no <= len(to_do_list):
            new_task = input("Enter updated Task :")
            to_do_list[task_no-1]["task"] = new_task
            print("Task updated successfully !")      
        else:
            print("Invalid task number!")

    elif choice == '4':
        task_no = int(input("Enter task number to mark task as completed:"))
        if 0 < task_no <= len(to_do_list):
            to_do_list[task_no-1]["status"]="Completed"
            print("Task deleted succesfully !")                  
        else:
            print("Invalide task number !")            

    elif choice == '5':
        task_no = int(input("Enter task number to delete:"))
        if 0 < task_no <= len(to_do_list):
            to_do_list.pop(task_no-1)
            print("Task deleted succesfully !")                  
        else:
            print("Invalide task number !") 

    elif choice == '6':
        print("Exiting...Thank you !")
        break

    else:
        print("Invalide choice, please try again")           