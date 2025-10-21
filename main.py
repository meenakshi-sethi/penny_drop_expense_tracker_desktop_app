# Running the application

import sys # for system functions
from PyQt6.QtWidgets import QApplication, QMessageBox
from app import ExpenseApp  # import the ExpenseApp class from app.py

def main():
    app = QApplication(sys.argv)  # create an instance of QApplication to run the application smoothly

    window = ExpenseApp()  # create an instance of the ExpenseApp class and represent the actual app itself
    window.show()  # show the app window

    sys.exit(app.exec())  # execute the app and ensure a clean exit


if __name__ == "__main__":
    main()  # call the main function to run the application
