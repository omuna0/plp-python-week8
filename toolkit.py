
# ==========================================
# PERSONAL MINI-TOOLKIT
# PLP PYTHON WEEK 8 FINAL PROJECT
# ==========================================

# Lists to store information during the program
tasks = []
shopping_items = []


# TOOL 1: SIMPLE CALCULATOR
# Performs basic mathematical calculations.
def calculator():
    print("\n===== SIMPLE CALCULATOR =====")

    try:
        num1 = float(input("Enter the first number: "))
        num2 = float(input("Enter the second number: "))

        print("\nChoose an operation:")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")

        operation = input("Enter your choice (1-4): ").strip()

        if operation == "1":
            result = num1 + num2
            print(f"The answer is: {result}")

        elif operation == "2":
            result = num1 - num2
            print(f"The answer is: {result}")

        elif operation == "3":
            result = num1 * num2
            print(f"The answer is: {result}")

        elif operation == "4":
            if num2 == 0:
                print("Sorry! Division by zero is not allowed.")
            else:
                result = num1 / num2
                print(f"The answer is: {result}")

        else:
            print("Invalid operation. Please choose 1-4.")

    except ValueError:
        print("Invalid input! Please enter numbers only.")


# TOOL 2: TO-DO LIST
# Allows users to add, view and remove tasks.
def todo_list():

    while True:
        print("\n===== TO-DO LIST =====")
        print("1. Add a task")
        print("2. View tasks")
        print("3. Remove a task")
        print("4. Return to main menu")

        choice = input("Choose an option (1-4): ").strip()

        if choice == "1":
            task = input("Enter your task: ").strip()

            if task:
                tasks.append(task)
                print(f"Task '{task}' added successfully!")
            else:
                print("Task cannot be empty.")

        elif choice == "2":
            print("\nYOUR TASKS")

            if len(tasks) == 0:
                print("You have no tasks yet.")
            else:
                for number, task in enumerate(tasks, start=1):
                    print(f"{number}. {task}")

        elif choice == "3":
            if len(tasks) == 0:
                print("There are no tasks to remove.")
                continue

            for number, task in enumerate(tasks, start=1):
                print(f"{number}. {task}")

            try:
                number = int(input("Enter the task number to remove: "))

                if 1 <= number <= len(tasks):
                    removed = tasks.pop(number - 1)
                    print(f"Task '{removed}' removed successfully!")
                else:
                    print("Invalid task number.")

            except ValueError:
                print("Please enter a valid number.")

        elif choice == "4":
            print("Returning to the main menu...")
            break

        else:
            print("Invalid choice. Please select between 1 and 4.")


# TOOL 3: SHOPPING LIST
# Allows users to add and view shopping items.
def shopping_list():

    while True:
        print("\n===== SHOPPING LIST =====")
        print("1. Add shopping item")
        print("2. View shopping list")
        print("3. Return to main menu")

        choice = input("Choose an option (1-3): ").strip()

        if choice == "1":
            item = input("Enter shopping item: ").strip()

            if item:
                shopping_items.append(item)
                print(f"'{item}' added to your shopping list!")
            else:
                print("Shopping item cannot be empty.")

        elif choice == "2":
            print("\nYOUR SHOPPING LIST")

            if len(shopping_items) == 0:
                print("Your shopping list is empty.")
            else:
                for number, item in enumerate(shopping_items, start=1):
                    print(f"{number}. {item}")

        elif choice == "3":
            print("Returning to the main menu...")
            break

        else:
            print("Invalid choice. Please select between 1 and 3.")


# TOOL 4: NUMBER CHECKER
# Determines whether a whole number is even or odd.
def number_checker():

    print("\n===== NUMBER CHECKER =====")

    try:
        number = int(input("Enter a whole number: "))

        if number % 2 == 0:
            print(f"{number} is an EVEN number.")
        else:
            print(f"{number} is an ODD number.")

    except ValueError:
        print("Invalid input! Please enter a whole number.")


# MAIN MENU
# Displays the available tools and controls the program.
def main():

    print("=" * 40)
    print("       WELCOME TO PERSONAL MINI-TOOLKIT")
    print("=" * 40)
    print("Your everyday tools in one simple program!")

    # Repeat the menu until the user chooses to quit.
    while True:

        print("\n========== MAIN MENU ==========")
        print("1. Simple Calculator")
        print("2. To-Do List")
        print("3. Shopping List")
        print("4. Number Checker")
        print("5. Quit")
        print("===============================")

        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            calculator()

        elif choice == "2":
            todo_list()

        elif choice == "3":
            shopping_list()

        elif choice == "4":
            number_checker()

        elif choice == "5":
            print("\nThank you for using Personal Mini-Toolkit!")
            print("Have a wonderful day. Goodbye!")
            break

        else:
            print(f"Sorry, '{choice}' is not a valid option.")
            print("Please choose a number between 1 and 5.")


# Start the program
if __name__ == "__main__":
    main()
