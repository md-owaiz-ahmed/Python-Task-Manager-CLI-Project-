tasks=[]
completed=[]
priority=[]
dates=[]

# Load old tasks from file
try:
    file=open("tasks.txt", "r")

    for line in file:
        task,p,date,status=line.strip().split("|")
        tasks.append(task)
        priority.append(p)
        dates.append(date)
        completed.append(status=="True")
    file.close()

except FileNotFoundError:
    pass    

while True:
    print("\n 1 Add Task")
    print("2 View Task")
    print("3 Complete Task")
    print("4 Remove Task")
    print("5 Save Task")
    print("6 Exit")

    choice=int(input("Enter the choice :"))
    if choice == 1:
        task=input("Enter Task :")
        p=input("Priority High/Medium/Low :")
        d=input("enter due date :")
        tasks.append(task)
        priority.append(p)
        dates.append(d)
        completed.append(False)

        print("Task Added")

    elif choice == 2:
        if len(tasks) == 0:
            print("No Task Available")
        else:
            for i in range(len(tasks)):
                status = "Done" if completed[i] else "pending"

                print("\n Task : ", i+1)
                print("Name :", tasks[i])
                print("Priority :", priority[i])
                print("Due Date :", dates[i])
                print("Status :", status)  

    elif choice == 3:
        n=int(input("Enter completed task number :"))
        if n<=len(tasks):
            completed[n-1]=True  
        else:
            print("Invalid Number")

    elif choice == 4:
        n=int(input("Enter task number to remove :"))
        if n<=len(tasks):
            tasks.pop(n-1)
            priority.pop(n-1)
            dates.pop(n-1)
            completed.pop(n-1)
            print("Task Removed")
        else:
            print("Invalid Number")

    elif choice == 5:
        file=open("tasks.txt", "w")

        for i in range(len(tasks)):
            file.write(tasks[i] + "|" + priority[i] + "|" + dates[i] + "|" + str(completed[i]) + "\n" )

        file.close
        print("Saved Task")

    elif choice == 6:
    # auto save before exit
        file=open("tasks.txt", "w")

        for i in range(len(tasks)):
            file.write(tasks[i] + "|" + priority[i] + "|" + dates[i] + "|" + str(completed[i]) + "\n" )

        file.close()
        print("Good Bye")
    else:
        print("Invalid Choice")



