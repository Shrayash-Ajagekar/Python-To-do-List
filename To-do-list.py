def to_do_list():
    tasks = []
    while True:
        print("1. ADD TASKS ")
        print("2. REMOVE TASKS ")
        print("3. SHOW TASKS ")
        print("4. QUIT ")
    
        choice = int(input("ENTER YOUR CHOICE: "))
        
        if choice == 1:
            task = input("ADD TASK: ")
            tasks.append(task)
            print("tasks added",tasks)
        elif choice == 2:
            task = input("TASK TO REMOVE: ")
            if task in tasks:
                tasks.remove(task)
                print("task removed",tasks)    
            else:
                print("NOT FOUND! ")
        elif choice == 3:
            for i,task in enumerate(tasks,1):
                print(f"{1}. {task}")
        elif choice == 4:
            break
        else:
            print("invalid choice")

to_do_list()