import random

# -----------------------------
# Helper Functions
# -----------------------------
def get_yes_no(prompt):
    while True:
        response = input(prompt).strip().lower()
        if response in {"y", "n"}:
            return response
        print("Please type y or n.")

# -----------------------------
# Rock-Paper-Scissors
# -----------------------------
def rock_paper_scissors():
    game_rules = {"r": "s", "p": "r", "s": "p"}
    game_options = list(game_rules.keys())
    points_for_user = 0
    points_from_draw = 0
    points_for_computer = 0

    while True:
        choice_by_computer = random.choice(game_options)
        strong_against = game_rules[choice_by_computer]
        user_input = input("Take a guess... r, p or s? ").strip().lower()

        if user_input not in game_options:
            print("Invalid choice", user_input, ". Pick r, p, or s. Computer chose", choice_by_computer)
            continue

        if user_input != choice_by_computer and user_input != strong_against:
            print("Computer's choice was", choice_by_computer)
            points_for_user += 1
            print("You win!")

        elif user_input == choice_by_computer:
            print("Computer's choice was", choice_by_computer)
            points_from_draw += 1
            print("Draw!")

        else:
            print("Computer's choice was", choice_by_computer)
            points_for_computer += 1
            print("You lost!")

        print()
        if get_yes_no("Do you want to continue? (y/n) ") == "n":
            print("Final Score → You:", points_for_user, ", Draws:", points_from_draw, ", Computer:", points_for_computer)
            return

# -----------------------------
# School Schedule
# -----------------------------
def school_schedule():
    schedule = {
        "1": ["Spanish - SL", "EE Research Cafe", "Business Management - SL", "Theory of Knowledge (TOK)"],
        "2": ["Physics - HL", "Computer Science - HL", "ELL - SL", "Math AA - HL"],
        "3": ["Math AA - HL", "Business Management - SL", "Spanish - SL", "CAS"],
        "4": ["Physics - HL", "Theory of Knowledge (TOK)", "Business Management - SL", "Computer Science - HL"],
        "5": ["Physics - HL", "ELL - SL", "Computer Science - HL", "Math AA - HL"]
    }

    period_refs = [
        {"1", "1st", "first", "1st period"},
        {"2", "2nd", "second", "2nd period"},
        {"3", "3rd", "third", "3rd period"},
        {"4", "4th", "fourth", "4th period"}
    ]

    while True:
        input_day = input("What day is the subject? ").strip().lower()
        if input_day in schedule:
            subjects_list = schedule[input_day]
            while True:
                input_period = input("What period is it? ").strip().lower()
                found = False
                for i, ref_set in enumerate(period_refs):
                    if input_period in ref_set:
                        print(subjects_list[i])
                        found = True
                        break
                if found:
                    break
                elif input_period in {"e", "exit"}:
                    return
                else:
                    print("Sorry I don't understand.")
        elif input_day in {"e", "exit"}:
            return
        else:
            print("Sorry I didn't understand.")

# -----------------------------
# To-Do List
# -----------------------------
def todo_list():
    tasks = ["apple", "banana", "carrot", "dragonfruit"]
    print("Welcome to your incognito To-Do-List")

    while True:
        print()
        menu_select = input("Add (a), Remove (r), View (v), Exit (e)? ").strip().lower()

        if menu_select == "v":
            print(tasks)

        elif menu_select == "a":
            new_task = input("Task to add: ")
            if get_yes_no("Add " + new_task + "? (y/n) ") == "y":
                tasks.append(new_task)
                print(new_task + " added.")
            else:
                print("Task cancelled.")

        elif menu_select == "r":
            try:
                remove_index = int(input("Task number to remove? ")) - 1
                remove_task = tasks[remove_index]
                if get_yes_no("Remove " + remove_task + "? (y/n) ") == "y":
                    tasks.pop(remove_index)
                    print(remove_task + " removed.")
                else:
                    print("Cancelled.")
            except (IndexError, ValueError):
                print("Invalid task number.")

        elif menu_select == "e":
            return

        elif menu_select == "del":
            if input("Type 'delete' to clear all tasks: ").strip().lower() == "delete":
                tasks.clear()
                print("List cleared.")
            else:
                print("Cancelled.")

        else:
            print("Invalid input.")
# -----------------------------
# Ramdom Number picker
# -----------------------------
def ramdom_number():
    roll_count = 0

    while True:
        print( )
        response = input("Want to roll the die... (y for yes /n for no)? ").strip().lower()

        if response == "y":
            print("Great, now pick a number range.")
            minimum = int(input("What is your lowest number? "))
            maximum = int(input("What is your highest number? "))
            die1 = random.randint(minimum, maximum)
            print("You rolled:", die1,)
            roll_count += 1

        elif response == "n":
            print("Ok, bye! You have rolled the dice ", roll_count , " times.")
            break
        
        else:
            print("Invalid input, please enter 'y' or 'n'")

# -----------------------------
# Main Menu
# -----------------------------
def main_menu():
    while True:
        print()
        print("=== Welcome to your TI-84 Tools ===")
        print("1 - Rock-Paper-Scissors")
        print("2 - School Schedule")
        print("3 - To-Do List")
        print("4 - Ramdom Number Picker")
        print("5 - Exit")

        choice = input("Enter 1, 2, 3, 4 or 5: ").strip()
        if choice == "1":
            rock_paper_scissors()
        elif choice == "2":
            school_schedule()
        elif choice == "3":
            todo_list()
        elif choice == "4":
            ramdom_number()
        elif choice == "5":
            print("Goodbye")
            exit
        else:
            print("Invalid choice.")

# -----------------------------
# Starts the program
# -----------------------------
main_menu()
