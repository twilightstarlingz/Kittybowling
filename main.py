import os
import sys
import platform
import shutil

from menu import show_menu
from bowling import play


def clear():
    os.system("cls" if os.name == "nt" else "clear")


def system_info():
    print("KITTY BOWLING")
    print("-" * 30)
    print("System :", platform.system())
    print("Python :", platform.python_version())

    size = shutil.get_terminal_size((80, 24))
    print("Terminal:", size.columns, "x", size.lines)


def main():
    while True:
        clear()

        system_info()
        print()

        choice = show_menu()

        clear()

        if choice == "1":
            play()

        elif choice == "2":
            print("ABOUT KITTY BOWLING")
            print("===================")
            print("A terminal bowling game featuring cats!")
            print("Made with Python.")

            input("\nTekan Enter untuk kembali...")

        elif choice == "3":
            print("Goodbye, miaw!")
            sys.exit()

        else:
            print("Pilihan tidak tersedia!")
            input("\nTekan Enter untuk kembali...")


if __name__ == "__main__":
    main()
