from .Task import Task

class App:
    def __init__(self):
        self.__todos = []
    def get_todos(self):
        return self.__todos
    def get_todo(self, task_id):
        for todo in self.__todos: # O(n) We Can implement Binary Search in the future to make it O(log n)
            if todo.get_id() == task_id:
                return todo
    def add_todo(self, title):
        task = Task(title)
        self.__todos.append(task)
    def toggle_check_todo(self, task_id):
        for todo in self.__todos: # O(n) We Can implement Binary Search in the future to make it O(log n)
            if todo.get_id() == task_id:
                todo.set_is_checked(~todo.get_is_checked())
    def remove_todo(self, task_id):
        for i, todo in enumerate(self.__todos): # O(n) We Can implement Binary Search in the future to make it O(log n)
            if todo.get_id() == task_id:
                self.__todos.pop(i)
    def edit_todo(self, new_title,task_id):
        for i, todo in enumerate(self.__todos): # O(n) We Can implement Binary Search in the future to make it O(log n)
            if todo.get_id() == task_id:
                todo.set_title(new_title)