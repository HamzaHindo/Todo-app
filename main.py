"""
Miro Diagrams(UML Class, Flow Chart): https://miro.com/app/board/uXjVJ0CXpk8=/?share_link_id=208816336824
"""

import sys
from todo_app.classes.App import App
from todo_app.utils import getInputList, getIntInput


def main():
    app = App()

    while True:
        todos = app.get_todos()
        print("=" * 40)
        print(f"📋 Tasks!")
        print("-" * 40)

        if todos:
            for index, todo in enumerate(todos, 1):
                status_symbol = "✅" if todo.get_is_checked() else " "
                
                # Use ANSI code for strikethrough if done
                STRIKETHROUGH = '\033[9m'
                RESET = '\033[0m'
                
                display_text = f"{index}. [{status_symbol}] {todo.get_title()}"
                
                if todo.get_is_checked():
                    print(f"{STRIKETHROUGH}{display_text}{RESET}")
                else:
                    print(display_text)
        else:
            print("Congrats You have nothing to do ^_^")
        print("=" * 40)

        choice = getInputList(["Add new task", "Toggle Check", "Remove Task", "Edit Task"])
        if choice == 1:
            title = input("Title => ")
            app.add_todo(title)
        elif choice == 2:
            index = getIntInput("Enter task number")
            app.toggle_check_todo(todos[index-1].get_id())
        elif choice == 3:
            index = getIntInput("Enter task number")
            app.remove_todo(todos[index-1].get_id())
        elif choice == 4:
            index = getIntInput("Enter task number")
            title = input("New title => ")
            app.edit_todo(title, todos[index-1].get_id())

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        sys.exit("\nGood Bye!")