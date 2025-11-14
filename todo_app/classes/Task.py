class Task:
    __next_id = 1
    def __init__(self, title = ""):
        self.__title = title
        self.__is_checked = False
        self.__id = Task.__next_id
        Task.__next_id += 1
    def get_title(self):
        return self.__title
    def set_title(self, value):
        self.__title = value
    def get_is_checked(self):
        return self.__is_checked
    def set_is_checked(self, value):
        self.__is_checked = value
    def get_id(self):
        return self.__id
    def print(self):
        STRIKETHROUGH_CODE = '\033[9m'
        RESET_CODE = '\033[0m'
        if self.__is_checked:
            return f"{STRIKETHROUGH_CODE}{self.__title}{RESET_CODE}"
        else:
            return self.__title