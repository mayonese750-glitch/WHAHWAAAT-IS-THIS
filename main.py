import zipfile
import os


class Library:
    def __init__(self):
        self.archives = []

    def add(self, path):
        if os.path.exists(path) and path.endswith(".zip"):
            self.archives.append(path)
        else:
            print("Это не zip-файл")

    def show(self):
        for i in range(len(self.archives)):
            print(i, "-", self.archives[i])

    def get(self, index):
        return self.archives[index]


class Menu:
    def __init__(self, library):
        self.library = library

    def start(self):
        while True:
            print("\n1 - добавить архив")
            print("2 - показать архивы")
            print("3 - открыть архив")
            print("4 - распаковать архив")
            print("0 - выход")

            choice = input("Выбор: ")

            if choice == "1":
                path = input("Путь к zip: ")
                self.library.add(path)

            elif choice == "2":
                self.library.show()

            elif choice == "3":
                self.library.show()
                index = int(input("Индекс: "))
                archive = self.library.get(index)

                zipf = zipfile.ZipFile(archive, "r")
                for name in zipf.namelist():
                    print(name)
                zipf.close()

            elif choice == "4":
                self.library.show()
                index = int(input("Индекс: "))
                archive = self.library.get(index)
                folder = input("Папка для распаковки: ")

                zipf = zipfile.ZipFile(archive, "r")
                zipf.extractall(folder)
                zipf.close()
                print("Готово")

            elif choice == "0":
                break

            else:
                print("Неверный выбор")


if __name__ == "__main__":
    lib = Library()
    menu = Menu(lib)
    menu.start()
