
def show_tasks(tasks):
    if not tasks:
        print("Your to-do list is empty.")
    else:
        print("Your to-do list:")
        for i, task in enumerate(tasks, start=1):
            print(f"{i}. {task}")

def add_task(tasks):
    task = input("Enter a new task: ")
    tasks.append(task)
    print(f"Task '{task}' added!")

def remove_task(tasks):
    show_tasks(tasks)
    if tasks:
        try:
            num = int(input("Enter the number of the task to remove: "))
            if 1 <= num <= len(tasks):
                removed = tasks.pop(num - 1)
                print(f"Task '{removed}' removed!")
            else:
                print("Invalid task number.")
        except ValueError:
            print("Please enter a valid number.")

def main():
    tasks = []
    while True:
        print("\nOptions: 1) Show tasks  2) Add task  3) Remove task  4) Quit")
        choice = input("Choose an option: ")

        try:
            if choice == "1":
                show_tasks(tasks)
            elif choice == "2":
                add_task(tasks)
            elif choice == "3":
                remove_task(tasks)
            elif choice == "4":
                print("Goodbye!")
                break
            else:
                print("Invalid choice, please try again.")
        except Exception as e:
            print("An error occurred:", e)

main()
