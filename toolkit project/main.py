from utilities import datetime_utils
from utilities import math_utils
from utilities import random_utils
from utilities import uuid_utils
from utilities import file_utils
from utilities import explorer
import math

def menu():

    while True:

        print("\n===== ADVANCED TOOLKIT MENU =====")
        print("1 Show Date & Time")
        print("2 Calculate Working Hours")
        print("3 Square Root")
        print("4 Generate OTP")
        print("5 Generate Strong Password")
        print("6 Generate UUID")
        print("7 Save Log")
        print("8 Read Log")
        print("9 Explore Math Module")
        print("10 Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            datetime_utils.show_datetime()

        elif choice == "2":
            datetime_utils.calculate_work_hours()

        elif choice == "3":
            num = float(input("Enter number: "))
            print("Square Root:", math_utils.square_root(num))

        elif choice == "4":
            print("OTP:", random_utils.generate_otp())

        elif choice == "5":
            print("Password:", random_utils.strong_password())

        elif choice == "6":
            print("UUID:", uuid_utils.generate_uuid())

        elif choice == "7":
            data = input("Enter log data: ")
            file_utils.write_log(data)

        elif choice == "8":
            file_utils.read_log()

        elif choice == "9":
            explorer.explore_module(math)

        elif choice == "10":
            print("Program Closed")
            break

        else:
            print("Invalid choice")

if __name__ == "__main__":
    menu()