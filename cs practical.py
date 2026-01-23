import mysql.connector as mycon
from datetime import date,timedelta
from tabulate import tabulate

print("Program Started")

con = mycon.connect(host="localhost",user="root",passwd="",database="todo_db")
cur = con.cursor()
  
def add_task():
    name = input("Enter task name: ")
    category = input("Enter category: ")
    priority = input("Enter priority (High/Medium/Low): ")
    deadline = input("Enter deadline (YYYY-MM-DD): ")

    cur.execute("INSERT INTO tasks (task_name, category, priority, deadline, status) VALUES (%s,%s,%s,%s,%s)",(name, category, priority, deadline, "Pending"))
    
    con.commit()
    print("Task added successfully")

def view_tasks():
    cur.execute("SELECT * FROM tasks")
    data = cur.fetchall()
    
    # showing data in tabular form
    print(tabulate(data, headers=["ID", "Task Name", "Category", "Priority", "Deadline", "Status"], tablefmt="simple_grid"))
    # for r in data:
    #     print("\n",r[0],"\t", r[1],"\t", r[2],"\t", r[3],"\t", r[4],"\t", r[5])
    #     print()


def mark_completed():
    task_id = int(input("Enter task ID: "))

    cur.execute("UPDATE tasks SET status='Completed' WHERE id=%s",(task_id,))

    con.commit()
    print("Task marked as completed")

def view_today():
    today = date.today()
                    
    cur.execute("SELECT * FROM tasks WHERE deadline=%s",(today,))
    data = cur.fetchall()
    # print(data)
    print(tabulate(data, headers=["ID", "Task Name", "Category", "Priority", "Deadline", "Status"], tablefmt="simple_grid"))

def view_week():
    today = date.today()
    week = today + timedelta(days=7)
                    
    cur.execute("SELECT * FROM tasks WHERE deadline BETWEEN %s AND %s",(today, week))
    data = cur.fetchall()
    # print(data)
    print(tabulate(data, headers=["ID", "Task Name", "Category", "Priority", "Deadline", "Status"], tablefmt="simple_grid"))

def view_category():
    cate = "%"+input("Enter category: ")+"%"
                    
    cur.execute("SELECT * FROM tasks WHERE category LIKE %s", (cate,))
    data = cur.fetchall()
    # print(data)
    print(tabulate(data, headers=["ID", "Task Name", "Category", "Priority", "Deadline", "Status"], tablefmt="simple_grid"))

def view_deadline():
    ded = input("enter deadline(YYYY-MM-DD):")

    cur.execute("SELECT * FROM tasks WHERE deadline=%s",(ded,))
    data = cur.fetchall()
    print(tabulate(data, headers=["ID", "Task Name", "Category", "Priority", "Deadline", "Status"], tablefmt="simple_grid"))
    # print(data)
                    
def call():
    while True:
        print("\nSMART TO-DO LIST MANAGER")
        print("1.Add Task")
        print("2. View All Tasks")
        print("3. Mark Task as Completed")
        print("4. View Today's Tasks")
        print("5. View This Week's Tasks")
        print("6. View Tasks by category")
        print("7. View Tasks by Deadline")
        print("8. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_task()
        elif choice == "2":
            view_tasks()
        elif choice == "3":
            mark_completed()
        elif choice == "4":
            view_today()
        elif choice == "5":
            view_week()
        elif choice == "6":
            view_category()
        elif choice == "7":
            view_deadline()
        elif choice == "8":
            print("Thank you")
            break
        else:
            print("Invalid choice")

call()


            
            
            
            
            


