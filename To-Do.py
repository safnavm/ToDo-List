import mysql.connector  

conn = mysql.connector.connect(  
    host = "localhost", 
    username = "root",
    password = "root",
    database = "todo_list"  
)

cursor = conn.cursor() 

def view_tasks(): 
    cursor.execute("select id,title,done from tasks") 
    rows = cursor.fetchall() 
    if not rows:
        print("No Tasks Yet!\n") 
    else:
        for idx, (task_id,title,done) in enumerate(rows,start=1):
            status = "✔️" if done else ""
            print(f"{idx}.{title}{status}")
        print()

def add_task(): 
    task = input("Enter New Task: ").strip().capitalize() 
    if task:  
        cursor.execute("insert into tasks(title,done)values(%s,0)",(task,))  
        conn.commit()  
        print("Task added successfully!\n")
    else:
        print("Please enter a task!\n") 

def mark_task(): 
    # view_tasks() 
    cursor.execute("select id,title,done from tasks")
    rows = cursor.fetchall()

    if not rows:
        print("No Task Yet!\n")
        return
    for idx,(task_id,title,done) in enumerate(rows, start=1):
        status = "✔️" if done else ""
        print(f"{idx}. {title} {status}")
    print()
    try:
        num = int(input("Enter the task number to mark as done: "))
        if 1 <= num <= len(rows):
            real_id = rows[num-1][0]
            if rows[num-1][2] == 1:
                print("Task already marked as done!\n")
            else:
                cursor.execute("update tasks set done = 1 where id = %s",(real_id,))
                conn.commit()
                print("Task marked as done!\n")
        else:
            print("Invalid Task Number!\n")
        
    except ValueError:
        print("Please enter a valid task number!\n")
    
def remove_task(): 
    cursor.execute("select id,title,done from tasks")
    rows = cursor.fetchall()

    if not rows:
        print("No Tasks Yet!\n")
        return
    
    for idx, (task_id, title, done) in enumerate(rows, start=1):
        status = "✔️" if done else ""
        print(f"{idx}. {title} {status}")
    print()
    try:
        num = int(input("Enter the task number to remove: "))
        if 1 <= num <= len(rows):
            real_id = rows[num-1][0]   
            cursor.execute("DELETE FROM tasks WHERE id = %s", (real_id,))
            conn.commit()
            print("Task removed!\n")
        else:
            print("Invalid task number!\n")
    except ValueError:
        print("Please enter a valid number!\n")

print()
print("       Welcome to Task Ledger       ")
print("....................................\n")
print(" Keep track of your tasks with ease! ")
print()


while True:
    print("  To-Do List Menu  ")
    print("....................")
    print()
    print("   1.VIEW TASKS")
    print("   2.ADD TASK")
    print("   3.MARK TASK AS DONE")
    print("   4.REMOVE TASK")
    print("   5.EXIT")
    print()

    choice = input("choose an option [1-5] : ")

    if choice == "1":
        view_tasks()
    elif choice == "2":
        add_task()
    elif choice == "3":
        mark_task()
    elif choice == "4":
        remove_task()
    elif choice == "5":
        print("All done for today! See you later! 😊")
        break
    else:
        print("Oops your option was invalid!! , enter a valid option!")

cursor.close()
conn.close()